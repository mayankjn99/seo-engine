"""Provenance-separated gap report."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from seo_engine.envelope import empty_coverage, make_envelope, tool_identity, unavailable
from seo_engine.io_util import read_json, read_url_list, write_json
from seo_engine.schema_validate import validate_instance


def build_gap_report(
    *,
    own: dict[str, Any],
    competitors: dict[str, Any],
    seeds_path: Path | None,
    gsc_rows: list[dict[str, Any]] | None,
    out_dir: Path,
    run_id: str,
    execution_mode: str,
    fetched_urls: list[str] | None = None,
) -> dict[str, Any]:
    own_terms = _page_terms(own, origin="own_site")
    competitor_terms = _page_terms(competitors, origin="competitor")
    sitemap_topics = _sitemap_topics(own) + _sitemap_topics(competitors)
    seeds = []
    if seeds_path and seeds_path.is_file():
        seeds = [
            {"phrase": line, "data_class": "operator_seed_hypothesis", "origin": str(seeds_path)}
            for line in read_url_list(seeds_path)
        ]
    gsc_rows = gsc_rows or []

    own_phrases = {item["phrase"] for item in own_terms}
    competitor_phrases = {item["phrase"] for item in competitor_terms}
    fetched = set(fetched_urls or [])
    fetched.update(_page_urls(own))
    fetched.update(_page_urls(competitors))

    rows: list[dict[str, Any]] = []
    gap_index = 1

    def add_row(phrase: str, kind: str, sources: list[dict[str, Any]], intent: str | None = None) -> None:
        nonlocal gap_index
        rows.append(
            {
                "gap_id": f"gap-{gap_index:03d}",
                "phrase": phrase,
                "gap_kind": kind,
                "sources": sources,
                "intent_hypothesis": intent,
                "volume": None,
                "rank": None,
                "difficulty": None,
            }
        )
        gap_index += 1

    for phrase in sorted(competitor_phrases - own_phrases):
        sources = [item["source"] for item in competitor_terms if item["phrase"] == phrase]
        add_row(phrase, "competitor_only_term", sources, intent="informational")
    for phrase in sorted(own_phrases - competitor_phrases):
        sources = [item["source"] for item in own_terms if item["phrase"] == phrase]
        add_row(phrase, "own_only_term", sources)
    for phrase in sorted(own_phrases & competitor_phrases):
        sources = [item["source"] for item in own_terms + competitor_terms if item["phrase"] == phrase]
        add_row(phrase, "shared_term", sources)

    own_text_blob = " ".join(own_phrases)
    for seed in seeds:
        phrase = seed["phrase"].lower()
        mapped = any(phrase in (url or "").lower() or phrase in own_text_blob for url in fetched)
        if not mapped:
            add_row(
                seed["phrase"],
                "seed_without_page",
                [{"data_class": "operator_seed_hypothesis", "origin": seed["origin"], "url": None}],
                intent="hypothesis",
            )

    page_map = []
    for topic in sitemap_topics:
        topic_url = topic.get("url") or _url_for_topic(topic.get("topic") or "", fetched)
        mapped_url = topic_url if topic_url in fetched else None
        status = "mapped" if mapped_url else ("url_not_fetched" if topic_url else "unmapped")
        page_map.append({"topic": topic["topic"], "mapped_url": mapped_url, "mapping_status": status})
        if status != "mapped":
            add_row(
                topic["topic"],
                "sitemap_topic_without_page",
                [
                    {
                        "data_class": "sitemap_topic",
                        "origin": topic.get("source_sitemap_url") or "sitemap",
                        "url": topic_url,
                    }
                ],
            )

    clusters = _clusters([row["phrase"] for row in rows if row["gap_kind"] == "competitor_only_term"])

    columns = {
        "extracted_page_term": {
            "present": bool(own_terms or competitor_terms),
            "item_count": len(own_terms) + len(competitor_terms),
            "unavailable_reason": None,
        },
        "sitemap_topic": {
            "present": bool(sitemap_topics),
            "item_count": len(sitemap_topics),
            "unavailable_reason": None if sitemap_topics else "not_fetched",
        },
        "operator_seed_hypothesis": {
            "present": bool(seeds),
            "item_count": len(seeds),
            "unavailable_reason": None if seeds else "not_fetched",
        },
        "gsc_query_row": {
            "present": bool(gsc_rows),
            "item_count": len(gsc_rows) if gsc_rows else None,
            "unavailable_reason": None if gsc_rows else "credential_absent",
        },
        "provider_rank_or_volume": {
            "present": False,
            "item_count": None,
            "unavailable_reason": "paid_provider_absent",
        },
    }

    unavailable_fields = [
        unavailable("provider_rank_or_volume", "paid_provider_absent", "No paid rank or volume provider ran"),
    ]
    if not gsc_rows:
        unavailable_fields.append(unavailable("gsc_query_row", "credential_absent", "No GSC export supplied"))

    coverage = empty_coverage(["Gap uses extraction records and operator seeds. Columns stay separate."])
    coverage["urls_requested"] = len(fetched)
    coverage["urls_fetched"] = len(fetched)

    artifact = make_envelope(
        artifact_type="gap_report",
        run_id=run_id,
        execution_mode=execution_mode,
        tools=[tool_identity("seo_engine.gap", "gap", version="0.1.0", invoked_as="python_library")],
        coverage=coverage,
        unavailable_fields=unavailable_fields,
        limitations=[
            "Missing volume, rank, and difficulty stay null.",
            "Seed queries are operator_seed_hypothesis, not verified keywords.",
            "extracted_page_term rows are not gsc_query_row or provider_rank_or_volume.",
            "Intent labels are hypotheses.",
        ],
        target=own.get("target"),
        evidence_tag="fixture" if execution_mode == "fixture" else "verified_source_observation",
    )
    artifact["columns"] = columns
    artifact["rows"] = rows
    artifact["clusters"] = clusters
    artifact["page_map"] = page_map
    validate_instance(artifact, "gap-report.schema.json")
    write_json(out_dir / "gap-report.json", artifact)
    return artifact


def load_extraction(path: Path) -> dict[str, Any]:
    return read_json(path)


def _page_terms(record: dict[str, Any], origin: str) -> list[dict[str, Any]]:
    items = []
    for page in record.get("pages") or []:
        url = page.get("source_url")
        for term in page.get("terms") or []:
            phrase = (term.get("text") or "").strip().lower()
            if not phrase:
                continue
            items.append(
                {
                    "phrase": phrase,
                    "source": {
                        "data_class": "extracted_page_term",
                        "origin": origin,
                        "url": url,
                    },
                }
            )
    return items


def _sitemap_topics(record: dict[str, Any]) -> list[dict[str, Any]]:
    topics = []
    seen = set()
    for page in record.get("pages") or []:
        for topic in page.get("sitemap_topics") or []:
            key = topic.get("topic")
            if not key or key in seen:
                continue
            seen.add(key)
            topics.append(topic)
    return topics


def _page_urls(record: dict[str, Any]) -> set[str]:
    return {page.get("source_url") for page in record.get("pages") or [] if page.get("source_url")}


def _url_for_topic(topic: str, fetched: set[str]) -> str | None:
    slug = topic.replace(" ", "-").strip("-")
    for url in sorted(fetched):
        path = url.rstrip("/").split("/")[-1]
        if path == slug or topic.replace(" ", "") in url.replace("-", "").replace("/", ""):
            return url
        if slug and slug in url:
            return url
    return None


def _clusters(phrases: list[str]) -> list[dict[str, Any]]:
    buckets: dict[str, list[str]] = {}
    for phrase in phrases:
        key = phrase.split(" ")[0]
        buckets.setdefault(key, []).append(phrase)
    clusters = []
    index = 1
    for label, members in sorted(buckets.items()):
        if len(members) < 2:
            continue
        clusters.append(
            {
                "cluster_id": f"cluster-{index:03d}",
                "label": label,
                "member_phrases": members,
                "cluster_kind": "term_cluster",
            }
        )
        index += 1
    return clusters
