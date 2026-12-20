"""GSC file import. No login."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from seo_engine.errors import ConfigError
from seo_engine.io_util import read_json
from seo_engine.providers.base import provider_result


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
    rows = []
    for item in payload.get("rows") or []:
        rows.append(
            {
                "query": item.get("query"),
                "page": item.get("page"),
                "clicks": _null_if_missing(item.get("clicks")),
                "impressions": _null_if_missing(item.get("impressions")),
                "ctr": _null_if_missing(item.get("ctr")),
                "position": _null_if_missing(item.get("position")),
                "data_class": "gsc_query_row",
                "fixture": bool(payload.get("fixture", fixture)),
            }
        )
    links = []
    for item in payload.get("links") or []:
        links.append(
            {
                "linking_domain": item.get("linking_domain"),
                "target_page": item.get("target_page"),
                "fixture": bool(payload.get("fixture", fixture)),
            }
        )
    result = provider_result(
        provider_id="gsc_export",
        provider_class="gsc",
        status="ok",
        execution_mode="fixture" if fixture else "live_credentialed",
        rows=rows,
        tool={"name": "gsc-file-import", "version": "0.1.0", "revision": None},
    )
    result["unknown_fields"] = {"links": links}
    return result


def _null_if_missing(value: Any) -> Any:
    if value is None or value == "":
        return None
    return value
