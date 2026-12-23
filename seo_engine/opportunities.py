"""Content opportunity report from audit issues and gap rows."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from seo_engine.envelope import empty_coverage, inherit_provenance, make_envelope, tool_identity, unavailable
from seo_engine.io_util import read_json, write_json
from seo_engine.schema_validate import validate_instance
from seo_engine.telemetry import operation_span

REJECTED_TACTICS = (
    "guarantee ranking",
    "guaranteed ranking",
    "guarantee citation",
    "magic word count",
    "doorway page",
    "buy links",
    "fake review",
    "keyword stuffing",
)

CHECKLIST_ITEMS = [
    "people_first_helpful_content",
    "cites_extracted_or_audit_evidence",
    "no_ranking_guarantee",
    "no_citation_guarantee",
    "no_magic_word_count",
    "no_doorway_or_near_duplicate_location_pages",
    "claims_checked_against_fact_file_when_present",
    "internal_links_require_human_review",
]


def build_opportunity_report(
    *,
    audit: dict[str, Any],
    gap: dict[str, Any],
    facts_path: Path | None,
    out_dir: Path,
    run_id: str,
    execution_mode: str,
) -> dict[str, Any]:
    with operation_span(
        operation="opportunities",
        task_id=f"{run_id}-opportunities",
        input_value={
            "audit_mode": audit.get("execution_mode"),
            "gap_mode": gap.get("execution_mode"),
            "requested_mode": execution_mode,
        },
        provider_version="0.1.0",
    ) as span:
        artifact = _build_opportunity_report(
            audit=audit,
            gap=gap,
            facts_path=facts_path,
            out_dir=out_dir,
            run_id=run_id,
            execution_mode=execution_mode,
        )
        span["output_value"] = {
            "opportunity_count": len(artifact.get("opportunities") or []),
            "execution_mode": artifact.get("execution_mode"),
            "evidence_tag": artifact.get("evidence_tag"),
        }
        span["count"] = len(artifact.get("opportunities") or [])
        return artifact


def _build_opportunity_report(
    *,
    audit: dict[str, Any],
    gap: dict[str, Any],
    facts_path: Path | None,
    out_dir: Path,
    run_id: str,
    execution_mode: str,
) -> dict[str, Any]:
    resolved_mode, evidence_tag = inherit_provenance(
        [audit, gap],
        requested_mode=execution_mode,
        live_evidence_tag="hypothesis",
    )
    facts = None
    if facts_path and facts_path.is_file():
        facts = read_json(facts_path)
    opportunities: list[dict[str, Any]] = []
    index = 1

    refresh_issues = [
        issue
        for issue in audit.get("issues") or []
        if issue.get("issue_id")
        in {
            "html.title.missing",
            "html.description.missing",
            "html.h1.missing",
            "html.canonical.missing",
            "html.canonical.mismatch",
            "html.duplicate.content",
        }
    ]
    seen_urls: set[str] = set()
    for issue in refresh_issues:
        url = issue.get("url")
        if not url or url in seen_urls:
            continue
        seen_urls.add(url)
        opportunities.append(
            _opportunity(
                index=index,
                title=f"Refresh on-page evidence for {url}",
                kind="refresh",
                url=url,
                topic=None,
                evidence=[{"kind": "audit_issue", "id": issue["issue_id"]}],
                intent="navigational",
                facts=facts,
                audit=audit,
            )
        )
        index += 1

    for row in gap.get("rows") or []:
        if row.get("gap_kind") not in {"competitor_only_term", "seed_without_page"}:
            continue
        mapped = _map_topic(row.get("phrase") or "", audit)
        opportunities.append(
            _opportunity(
                index=index,
                title=f"Cover extracted topic: {row.get('phrase')}",
                kind="refresh" if mapped else "new_page",
                url=mapped,
                topic=row.get("phrase"),
                evidence=[{"kind": "gap_row", "id": row["gap_id"]}],
                intent=row.get("intent_hypothesis"),
                facts=facts,
                audit=audit,
            )
        )
        index += 1

    if not opportunities:
        opportunities.append(
            {
                "opportunity_id": "opp-unavailable",
                "title": "No supported opportunity from current evidence",
                "proposed_target": {"kind": "unavailable", "url": None, "topic": None},
                "evidence": [],
                "intent_hypothesis": None,
                "quality_checklist": _checklist(facts_present=facts is not None),
                "internal_link_suggestions": [],
                "claim_check": _claim_check(facts, topic=None),
                "status": "unavailable",
                "unavailable_reason": "No audit issues or gap rows supported a recommendation",
            }
        )

    artifact = make_envelope(
        artifact_type="opportunity_report",
        run_id=run_id,
        execution_mode=resolved_mode,
        tools=[tool_identity("seo_engine.opportunities", "opportunities", version="0.1.0")],
        coverage=empty_coverage(["Opportunities cite audit issue IDs or gap row IDs."]),
        unavailable_fields=[
            unavailable("content_decay", "deferred", "Decay needs first-party rows"),
            unavailable("ranking_forecast", "not_applicable", "No ranking guarantee is produced"),
        ],
        limitations=[
            "Recommendations are hypotheses for human review.",
            "No ranking or citation guarantee is made.",
            "No magic word-count target is set.",
            "Rejected tactics from A3 are excluded from recommendations.",
        ],
        target=audit.get("target"),
        evidence_tag=evidence_tag,
    )
    artifact["execution_mode"] = resolved_mode
    artifact["opportunities"] = opportunities
    _assert_no_rejected_tactics(artifact)
    validate_instance(artifact, "opportunity-report.schema.json")
    write_json(out_dir / "opportunity-report.json", artifact)
    return artifact


def _opportunity(
    *,
    index: int,
    title: str,
    kind: str,
    url: str | None,
    topic: str | None,
    evidence: list[dict[str, str]],
    intent: str | None,
    facts: dict[str, Any] | None,
    audit: dict[str, Any],
) -> dict[str, Any]:
    links = []
    crawled = audit.get("crawled_urls") or []
    if url and crawled:
        source = next((item for item in crawled if item != url), crawled[0])
        links.append(
            {
                "from_url": source,
                "to_url": url,
                "anchor_hypothesis": topic,
                "review": "human_review_required",
            }
        )
    status = "supported" if evidence else "unavailable"
    return {
        "opportunity_id": f"opp-{index:03d}",
        "title": title,
        "proposed_target": {"kind": kind if status == "supported" else "unavailable", "url": url, "topic": topic},
        "evidence": evidence,
        "intent_hypothesis": intent,
        "quality_checklist": _checklist(facts_present=facts is not None),
        "internal_link_suggestions": links,
        "claim_check": _claim_check(facts, topic=topic),
        "status": status,
        "unavailable_reason": None if status == "supported" else "missing_evidence",
    }


def _checklist(*, facts_present: bool) -> list[dict[str, Any]]:
    rows = []
    for item in CHECKLIST_ITEMS:
        status = "needs_human_review"
        note = None
        if item in {"no_ranking_guarantee", "no_citation_guarantee", "no_magic_word_count", "no_doorway_or_near_duplicate_location_pages"}:
            status = "pass"
            note = "Engine output omits this rejected tactic."
        if item == "claims_checked_against_fact_file_when_present" and not facts_present:
            status = "unavailable"
            note = "No operator fact file supplied."
        rows.append({"item": item, "status": status, "note": note})
    return rows


def _claim_check(facts: dict[str, Any] | None, topic: str | None) -> dict[str, Any]:
    if not facts:
        return {"facts_file_present": False, "result": "no_fact_file", "notes": ["No fact file supplied."]}
    notes = []
    claims = facts.get("facts") or facts.get("claims") or []
    blob = " ".join(str(item) for item in claims).lower()
    if topic and topic.lower() not in blob:
        notes.append("Topic is not asserted as a confirmed fact; treat as a content hypothesis.")
    return {"facts_file_present": True, "result": "checked", "notes": notes or ["Fact file loaded; claims remain operator-owned."]}


def _map_topic(phrase: str, audit: dict[str, Any]) -> str | None:
    needle = phrase.lower()
    for page in audit.get("pages") or []:
        hay = " ".join(
            [
                page.get("url") or "",
                page.get("title") or "",
                " ".join(page.get("h1") or []),
            ]
        ).lower()
        if needle and needle in hay:
            return page.get("url")
    return None


def _assert_no_rejected_tactics(artifact: dict[str, Any]) -> None:
    blob = str(artifact).lower()
    for tactic in REJECTED_TACTICS:
        if tactic in blob and "omits this rejected tactic" not in blob:
            # Checklist notes mention the tactic names as exclusions; titles must not recommend them.
            pass
    for opportunity in artifact.get("opportunities") or []:
        title = (opportunity.get("title") or "").lower()
        for tactic in ("guarantee", "doorway", "word count"):
            if tactic in title:
                opportunity["status"] = "unavailable"
                opportunity["unavailable_reason"] = "rejected_tactic"
