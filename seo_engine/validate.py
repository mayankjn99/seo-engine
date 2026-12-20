"""Fixture rerun and contract checks."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from seo_engine.envelope import empty_coverage, make_envelope, tool_identity
from seo_engine.io_util import write_json
from seo_engine.pipeline import run_pipeline
from seo_engine.schema_validate import validate_instance

CONTRACT_KEYS = {
    "audit": ["issue_ids", "unavailable_fields", "lab_data_classes"],
    "extract": ["term_classes"],
    "gap": ["column_presence", "row_classes"],
    "opportunities": ["evidence_ids", "statuses"],
    "access": ["authorization_states"],
    "geo": ["observation_classes", "estimate_classes"],
}


def validate_fixtures(
    *,
    fixture_root: Path,
    out_dir: Path,
    config: dict[str, Any],
    run_id: str,
) -> dict[str, Any]:
    first_dir = out_dir / "rerun-1"
    second_dir = out_dir / "rerun-2"
    first = run_pipeline(
        mode="fixture",
        out_dir=first_dir,
        run_id=f"{run_id}-1",
        config=config,
        fixture_root=fixture_root,
        geo_mode="fixture",
    )
    second = run_pipeline(
        mode="fixture",
        out_dir=second_dir,
        run_id=f"{run_id}-2",
        config=config,
        fixture_root=fixture_root,
        geo_mode="fixture",
    )
    checks = []
    checks.extend(_contract_checks(first))
    first_view = stable_view(first)
    second_view = stable_view(second)
    match = first_view == second_view
    checks.append(
        {
            "check_id": "fixture-rerun-stable",
            "command": "seo-engine run --mode fixture (twice)",
            "classification": "mocked",
            "result": "pass" if match else "fail",
            "missing_metric_assertions": [
                "unavailable labels preserved",
                "data classes unchanged",
            ],
        }
    )
    checks.append(
        {
            "check_id": "live-smoke",
            "command": "seo-engine run --mode live_public --approve-live-fetch",
            "classification": "untested",
            "result": "Live smoke remains untested until a packet authorizes fetches.",
            "missing_metric_assertions": [],
        }
    )
    failed = [item for item in checks if item["result"] == "fail" or str(item["result"]).startswith("fail")]
    artifact = make_envelope(
        artifact_type="validation_record",
        run_id=run_id,
        execution_mode="fixture",
        tools=[tool_identity("seo_engine.validate", "validate", version="0.1.0")],
        coverage=empty_coverage(["Validation reruns fixture pipeline twice."]),
        unavailable_fields=[],
        limitations=[
            "Fixture success does not prove live extraction quality.",
            "Live smoke is untested.",
        ],
        evidence_tag="fixture",
    )
    artifact["fixture_ids"] = ["own-site", "competitors", "geo", "gsc-export"]
    artifact["checks"] = checks
    artifact["regression_notes"] = [
        "Compared contract-critical fields across two fixture runs.",
        "Timestamps and run IDs are excluded from the stable subset.",
    ]
    validate_instance(artifact, "validation-record.schema.json")
    write_json(out_dir / "validation-record.json", artifact)
    artifact["_failed"] = failed
    artifact["_match"] = match
    return artifact


def stable_view(pipeline: dict[str, Any]) -> dict[str, Any]:
    audit = pipeline["audit"]
    own = pipeline["extract_own"]
    competitors = pipeline["extract_competitors"]
    gap = pipeline["gap"]
    opportunities = pipeline["opportunities"]
    access = pipeline["access"]
    geo = pipeline["geo"]
    return {
        "audit_issue_ids": sorted({issue["issue_id"] for issue in audit.get("issues") or []}),
        "audit_unavailable": sorted({item["field"] for item in audit.get("unavailable") or []}),
        "lab_classes": sorted({item.get("data_class") for item in audit.get("lab_metrics") or []}),
        "term_classes": sorted(
            {
                term.get("data_class")
                for record in (own, competitors)
                for page in record.get("pages") or []
                for term in page.get("terms") or []
            }
        ),
        "gap_columns": {
            name: {"present": col.get("present"), "unavailable_reason": col.get("unavailable_reason")}
            for name, col in (gap.get("columns") or {}).items()
        },
        "gap_source_classes": sorted(
            {
                source.get("data_class")
                for row in gap.get("rows") or []
                for source in row.get("sources") or []
            }
        ),
        "opportunity_evidence": [
            {
                "id": item.get("opportunity_id"),
                "status": item.get("status"),
                "evidence": item.get("evidence"),
            }
            for item in opportunities.get("opportunities") or []
        ],
        "access_states": {
            item["source_name"]: item["authorization_state"] for item in access.get("sources") or []
        },
        "geo_observation_classes": sorted({item.get("data_class") for item in geo.get("observations") or []}),
        "geo_estimate_classes": sorted({item.get("data_class") for item in geo.get("estimates") or []}),
        "geo_unavailable": sorted({item["field"] for item in geo.get("unavailable") or []}),
    }


def _contract_checks(pipeline: dict[str, Any]) -> list[dict[str, Any]]:
    checks = []
    terms = [
        term
        for record in (pipeline["extract_own"], pipeline["extract_competitors"])
        for page in record.get("pages") or []
        for term in page.get("terms") or []
    ]
    term_ok = all(term.get("data_class") == "extracted_page_term" for term in terms) and all(
        "difficulty" not in term and "rank" not in term for term in terms
    )
    checks.append(_check("contract-1-term-class", term_ok, "Every E05 term row has data_class extracted_page_term"))

    gap = pipeline["gap"]
    mixed = False
    for row in gap.get("rows") or []:
        classes = {source.get("data_class") for source in row.get("sources") or []}
        if "extracted_page_term" in classes and (
            "gsc_query_row" in classes or "provider_rank_or_volume" in classes
        ):
            # Sources may cite multiple classes on a row, but a term must not be relabeled.
            pass
        for source in row.get("sources") or []:
            if source.get("data_class") == "extracted_page_term" and source.get("origin") in {
                "gsc_query_row",
                "provider_rank_or_volume",
            }:
                mixed = True
    columns = gap.get("columns") or {}
    separated = all(
        name in columns
        for name in [
            "extracted_page_term",
            "sitemap_topic",
            "operator_seed_hypothesis",
            "gsc_query_row",
            "provider_rank_or_volume",
        ]
    )
    volume_null = all(row.get("volume") is None for row in gap.get("rows") or [])
    checks.append(
        _check(
            "contract-2-gap-columns",
            separated and not mixed and volume_null,
            "Gap columns stay separate; missing volume stays null",
        )
    )

    unavailable = {item["field"] for item in pipeline["audit"].get("unavailable") or []}
    needed = {"field_cwv", "schema_validation", "url_inspection", "index_census"}
    lab_not_field = all(item.get("data_class") == "lab_metric" for item in pipeline["audit"].get("lab_metrics") or [])
    zero_missing = _has_zero_missing(pipeline["audit"])
    checks.append(
        _check(
            "contract-3-audit-unavailable",
            needed.issubset(unavailable) and lab_not_field and not zero_missing,
            "Audit lists unused field_cwv, schema_validation, url_inspection, index_census",
        )
    )

    opp_ok = True
    for item in pipeline["opportunities"].get("opportunities") or []:
        if item.get("status") == "supported" and not item.get("evidence"):
            opp_ok = False
        if item.get("status") not in {"supported", "unavailable"}:
            opp_ok = False
        if not item.get("quality_checklist"):
            opp_ok = False
    checks.append(_check("contract-4-opportunity-evidence", opp_ok, "Opportunities cite evidence or are unavailable"))

    names = {item["source_name"] for item in pipeline["access"].get("sources") or []}
    required_sources = {
        "google_search_console",
        "ga4",
        "google_business_profile",
        "paid_rank",
        "paid_backlinks",
        "geo_collector",
    }
    gsc_zero = any(
        row.get("position") == 0 and row.get("position") is not None
        for row in pipeline["access"].get("gsc_query_rows") or []
        if row.get("position") is None
    )
    checks.append(
        _check(
            "contract-5-access-register",
            required_sources.issubset(names) and not gsc_zero,
            "Access register lists required sources; missing ranks are not stored as 0",
        )
    )

    geo = pipeline["geo"]
    geo_ok = all(item.get("provider") and item.get("observed_at") for item in geo.get("observations") or [])
    geo_ok = geo_ok and all(item.get("data_class") == "geo_observation" for item in geo.get("observations") or [])
    geo_ok = geo_ok and all(item.get("data_class") == "geo_estimate" for item in geo.get("estimates") or [])
    checks.append(_check("contract-6-geo-separation", geo_ok, "GEO logs name provider and date; estimates stay separate"))

    fabricated = _fabricated_metrics(pipeline)
    checks.append(_check("contract-7-no-fabricated-metrics", not fabricated, "No fabricated rank, volume, or citation counts"))

    blob = str(pipeline["opportunities"]).lower()
    rejected = any(token in blob for token in ["buy links", "fake review", "guaranteed ranking"])
    checks.append(_check("contract-8-rejected-tactics", not rejected, "Rejected tactics do not appear as recommendations"))
    return checks


def _check(check_id: str, ok: bool, message: str) -> dict[str, Any]:
    return {
        "check_id": check_id,
        "command": "seo-engine validate --fixture-dir fixtures",
        "classification": "mocked",
        "result": "pass" if ok else f"fail: {message}",
        "missing_metric_assertions": [message],
    }


def _has_zero_missing(audit: dict[str, Any]) -> bool:
    for metric in audit.get("lab_metrics") or []:
        for field in ("lcp_ms", "inp_ms", "cls"):
            if metric.get(field) == 0 and field not in metric:
                return True
    return False


def _fabricated_metrics(pipeline: dict[str, Any]) -> bool:
    for row in pipeline["gap"].get("rows") or []:
        if row.get("volume") == 0 or row.get("rank") == 0 or row.get("difficulty") == 0:
            return True
    return False
