"""GSC file import. No login."""

from __future__ import annotations

from pathlib import Path
from datetime import date
import math
from typing import Any

from seo_engine.errors import ConfigError
from seo_engine.io_util import read_json
from seo_engine.providers.base import provider_result


# ISO 3166-1 alpha-3 country codes, deliberately limited to assigned countries.
COUNTRY_CODES = frozenset("""AFG ALA ALB DZA ASM AND AGO AIA ATA ATG ARG ARM ABW AUS AUT AZE BHS BHR BGD BRB BLR BEL BLZ BEN BMU BTN BOL BES BIH BWA BVT BRA IOT BRN BGR BFA BDI CPV KHM CMR CAN CYM CAF TCD CHL CHN CXR CCK COL COM COG COD COK CRI CIV HRV CUB CUW CYP CZE DNK DJI DMA DOM ECU EGY SLV GNQ ERI EST SWZ ETH FLK FRO FJI FIN FRA GUF PYF ATF GAB GMB GEO DEU GHA GIB GRC GRL GRD GLP GUM GTM GGY GIN GNB GUY HTI HMD VAT HND HKG HUN ISL IND IDN IRN IRQ IRL IMN ISR ITA JAM JPN JEY JOR KAZ KEN KIR PRK KOR KWT KGZ LAO LVA LBN LSO LBR LBY LIE LTU LUX MAC MDG MWI MYS MDV MLI MLT MHL MTQ MRT MUS MYT MEX FSM MDA MCO MNG MNE MSR MAR MOZ MMR NAM NRU NPL NLD NCL NZL NIC NER NGA NIU NFK MKD MNP NOR OMN PAK PLW PSE PAN PNG PRY PER PHL PCN POL PRT PRI QAT REU ROU RUS RWA BLM SHN KNA LCA MAF SPM VCT WSM SMR STP SAU SEN SRB SYC SLE SGP SXM SVK SVN SLB SOM ZAF SGS SSD ESP LKA SDN SUR SJM SWE CHE SYR TWN TJK TZA THA TLS TGO TKL TON TTO TUN TUR TKM TCA TUV UGA UKR ARE GBR USA UMI URY UZB VUT VEN VNM VGB VIR WLF ESH YEM ZMB ZWE""".split())


def load_gsc_export(path: Path | None, *, fixture: bool) -> dict[str, Any]:
    if path is None or not path.is_file():
        return provider_result(
            provider_id="gsc_export",
            provider_class="gsc",
            status="unavailable",
            execution_mode="not_run",
            unavailable=[{"field": "gsc_query_row", "reason": "credential_absent"}],
            refusal_reason="credential_missing",
        )
    try:
        payload = read_json(path)
    except Exception as exc:  # noqa: BLE001
        raise ConfigError(f"Malformed GSC export: {exc}") from exc
    return parse_gsc_export(payload, fixture=fixture)


def parse_gsc_export(payload: Any, *, fixture: bool) -> dict[str, Any]:
    """Validate an export payload, retaining row-level fixture provenance."""
    if not isinstance(payload, dict) or not isinstance(payload.get("rows"), list):
        raise ConfigError("GSC export must contain a rows array")
    if "fixture" in payload and not isinstance(payload["fixture"], bool):
        raise ConfigError("GSC fixture flag must be boolean")
    links_data = payload.get("links", [])
    if not isinstance(links_data, list):
        raise ConfigError("GSC links must be an array")
    for link in links_data:
        if (not isinstance(link, dict) or not isinstance(link.get("linking_domain"), str)
                or not link["linking_domain"].strip() or
                (link.get("target_page") is not None and
                 (not isinstance(link["target_page"], str) or not link["target_page"].strip()))):
            raise ConfigError("Invalid GSC link row")
    rows = []
    for item in payload.get("rows") or []:
        if not isinstance(item, dict) or not isinstance(item.get("query"), str) or not item["query"].strip():
            raise ConfigError("GSC query must be a non-empty string")
        if "fixture" in item and not isinstance(item["fixture"], bool):
            raise ConfigError("GSC row fixture flag must be boolean")
        for key in ("date", "start_date", "end_date"):
            value = item.get(key)
            if value is not None:
                try:
                    if not isinstance(value, str) or date.fromisoformat(value).isoformat() != value:
                        raise ValueError()
                except ValueError as exc:
                    raise ConfigError(f"Invalid GSC {key}") from exc
        if item.get("start_date") and item.get("end_date") and item["start_date"] > item["end_date"]:
            raise ConfigError("GSC start_date after end_date")
        if item.get("date") and any(item.get(key) and item[key] != item["date"] for key in ("start_date", "end_date")):
            raise ConfigError("GSC daily date conflicts with reporting period")
        if item.get("property") is not None and (not isinstance(item["property"], str) or not item["property"].strip()):
            raise ConfigError("Invalid GSC property")
        if item.get("device") is not None and item["device"] not in ("DESKTOP", "MOBILE", "TABLET"):
            raise ConfigError("Invalid GSC device")
        if item.get("page") is not None and (not isinstance(item["page"], str) or not item["page"].strip()):
            raise ConfigError("Invalid GSC page")
        if item.get("country") is not None and (not isinstance(item["country"], str) or item["country"].upper() not in COUNTRY_CODES):
            raise ConfigError("Invalid GSC country")
        for key in ("clicks", "impressions", "ctr", "position"):
            value = _null_if_missing(item.get(key))
            if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0 or (key == "ctr" and value > 1) or (key == "position" and value < 1) or (key in ("clicks", "impressions") and not float(value).is_integer())):
                raise ConfigError(f"Invalid GSC {key}")
        clicks = _null_if_missing(item.get("clicks"))
        impressions = _null_if_missing(item.get("impressions"))
        if clicks is not None and impressions is not None and clicks > impressions:
            raise ConfigError("GSC clicks exceed impressions")
        ctr = _null_if_missing(item.get("ctr"))
        # Exports commonly round CTR to two decimal places (e.g. 1/9 -> 0.11).
        if clicks is not None and impressions is not None and ctr is not None:
            if (impressions == 0 and ctr != 0) or (impressions > 0 and abs(ctr - clicks / impressions) > 0.0050000001):
                raise ConfigError("GSC CTR inconsistent with clicks and impressions")
        rows.append(
            {
                **{key: item[key] for key in ("date", "start_date", "end_date", "country", "device", "property") if key in item},
                "query": item.get("query"),
                "page": item.get("page"),
                "clicks": _null_if_missing(item.get("clicks")),
                "impressions": _null_if_missing(item.get("impressions")),
                "ctr": _null_if_missing(item.get("ctr")),
                "position": _null_if_missing(item.get("position")),
                "data_class": "gsc_query_row",
                "fixture": bool(fixture or payload.get("fixture", False) or item.get("fixture", False)),
            }
        )
    links = []
    for item in links_data:
        links.append(
            {
                "linking_domain": item.get("linking_domain"),
                "target_page": item.get("target_page"),
                "fixture": bool(fixture or payload.get("fixture", False) or item.get("fixture", False)),
            }
        )
    result = provider_result(
        provider_id="gsc_export",
        provider_class="gsc",
        status="ok",
        execution_mode="fixture" if fixture or payload.get("fixture", False) or any(row["fixture"] for row in rows) or any(link["fixture"] for link in links) else "live_credentialed",
        rows=rows,
        tool={"name": "gsc-file-import", "version": "0.1.0", "revision": None},
    )
    result["unknown_fields"] = {"links": links}
    return result


def _null_if_missing(value: Any) -> Any:
    if value is None or value == "":
        return None
    return value
