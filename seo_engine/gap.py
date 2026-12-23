"""Provenance-separated gap report."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from seo_engine.envelope import empty_coverage, inherit_provenance, make_envelope, tool_identity, unavailable
from seo_engine.errors import ConfigError
from seo_engine.keywords import classify_intent, lexical_tfidf, comparable_decay
from seo_engine.io_util import read_json, read_url_list, write_json
from seo_engine.schema_validate import validate_instance
from seo_engine.telemetry import operation_span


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
    with operation_span(
        operation="gap",
        task_id=f"{run_id}-gap",
        input_value={
            "own_mode": own.get("execution_mode"),
            "competitor_mode": competitors.get("execution_mode"),
            "requested_mode": execution_mode,
        },
        provider_version="0.1.0",
    ) as span:
        artifact = _build_gap_report(
            own=own,
            competitors=competitors,
            seeds_path=seeds_path,
            gsc_rows=gsc_rows,
            out_dir=out_dir,
            run_id=run_id,
            execution_mode=execution_mode,
            fetched_urls=fetched_urls,
        )
        span["output_value"] = {
            "row_count": len(artifact.get("rows") or []),
            "execution_mode": artifact.get("execution_mode"),
            "evidence_tag": artifact.get("evidence_tag"),
        }
        span["count"] = len(artifact.get("rows") or [])
        return artifact


def _build_gap_report(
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
    resolved_mode, evidence_tag = inherit_provenance(
        [own, competitors],
        requested_mode=execution_mode,
        live_evidence_tag="verified_source_observation",
    )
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
    if resolved_mode != "fixture" and any(row.get("fixture") is True for row in gsc_rows):
        raise ConfigError("Fixture GSC rows cannot be mixed into a live gap report")

    own_phrases = {item["phrase"] for item in own_terms}
    competitor_phrases = {item["phrase"] for item in competitor_terms}
    # Only extraction records from the own site establish a mapping target.
    fetched = _page_urls(own)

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
        add_row(phrase, "competitor_only_term", sources, intent=classify_intent(phrase))
    for phrase in sorted(own_phrases - competitor_phrases):
        sources = [item["source"] for item in own_terms if item["phrase"] == phrase]
        add_row(phrase, "own_only_term", sources)
    for phrase in sorted(own_phrases & competitor_phrases):
        sources = [item["source"] for item in own_terms + competitor_terms if item["phrase"] == phrase]
        add_row(phrase, "shared_term", sources)

    own_text_blob = " ".join(own_phrases)
    for seed in seeds:
        phrase = seed["phrase"].lower()
        mapped = phrase in own_text_blob or any(phrase in url.lower() for url in fetched)
        if not mapped:
            add_row(
                seed["phrase"],
                "seed_without_page",
                [{"data_class": "operator_seed_hypothesis", "origin": seed["origin"], "url": None}],
                intent="hypothesis",
            )

    page_map = []
    for topic in sitemap_topics:
        declared_url = topic.get("url")
        mapped_url = declared_url if declared_url in fetched else _url_for_topic(topic.get("topic") or "", fetched)
        topic_url = declared_url or mapped_url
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

    # Exact observed own-page matches are explicit; no inferred mapping from competitors.
    existing_topics = {item["topic"] for item in page_map}
    for row in rows:
        phrase = row["phrase"]
        if phrase in existing_topics:
            continue
        urls = sorted({item["source"]["url"] for item in own_terms
                       if item["phrase"] == phrase and item["source"]["url"]})
        page_map.append({"topic": phrase, "mapped_url": urls[0] if urls else None,
                         "mapping_status": "mapped" if urls else "unmapped"})
        existing_topics.add(phrase)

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
        execution_mode=resolved_mode,
        tools=[tool_identity("seo_engine.gap", "gap", version="0.1.0", invoked_as="python_library")],
        coverage=coverage,
        unavailable_fields=unavailable_fields,
        limitations=[
            "Missing volume, rank, and difficulty stay null.",
            "Seed queries are operator_seed_hypothesis, not verified keywords.",
            "extracted_page_term rows are not gsc_query_row or provider_rank_or_volume.",
            "Intent labels are hypotheses.",
            "Gap provenance is inherited from input extraction records.",
        ],
        target=own.get("target"),
        evidence_tag=evidence_tag,
    )
    artifact["columns"] = columns
    artifact["rows"] = rows
    artifact["clusters"] = clusters
    artifact["page_map"] = page_map
    pages = own.get("pages") or []
    documents = {page["source_url"]: str(page.get("main_text") or "")
                 for page in pages if page.get("source_url") and page.get("main_text")}
    own_urls_by_phrase = {}
    for item in own_terms:
        if item["source"]["url"]:
            own_urls_by_phrase.setdefault(item["phrase"], set()).add(item["source"]["url"])
    duplicates = [{"phrase": phrase, "urls": sorted(urls), "interpretation": "shared extracted term; review for overlap, not proof of cannibalization"}
                  for phrase, urls in sorted(own_urls_by_phrase.items()) if len(urls) > 1]
    explanations = []
    for row in rows:
        observed_urls = {source.get("url") for source in row["sources"]
                         if source.get("data_class") == "extracted_page_term" and source.get("url")}
        count = len(observed_urls)
        explanations.append({"phrase": row["phrase"], "score": min(count, 3) / 3 if count else None,
                             "confidence": "low" if count else "unassessed",
                             "reason": "Evidence coverage: unique extracted-page URLs capped at three, divided by three; not demand, rank, or quality."})
    keyword_artifact = {
        "schema_version": 1,
        "artifact_type": "keyword_intelligence",
        "rows": rows,
        "gsc_query_rows": [{**row, "data_class": "gsc_query_row", "fixture": row.get("fixture", resolved_mode == "fixture")} for row in gsc_rows],
        "clusters": clusters,
        "page_map": page_map,
        "tfidf": lexical_tfidf(documents),
        "overlap_candidates": duplicates,
        "score_explanations": explanations,
        "period_comparisons": comparable_decay(gsc_rows),
        "limitations": ["Intent and extracted terms are hypotheses; extraction counts are not demand.",
                        "GSC position is an average for its recorded dimensions, not a global rank.",
                        "Missing rank, volume and difficulty remain null."],
    }
    validate_instance(keyword_artifact, "keyword-intelligence.schema.json")
    write_json(out_dir / "keyword-intelligence.json", keyword_artifact)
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
    """Group phrases by overlapping meaningful tokens, independently of order."""
    import re
    from seo_engine.terms import STOPWORDS

    remaining = sorted(set(phrases))
    tokens = {p: set(re.findall(r"[^\W_]+", p.casefold())) - STOPWORDS for p in remaining}
    clusters = []
    while remaining:
        component = [remaining.pop(0)]
        changed = True
        while changed:
            changed = False
            for phrase in remaining[:]:
                if any(tokens[phrase] & tokens[member] for member in component):
                    component.append(phrase)
                    remaining.remove(phrase)
                    changed = True
        if len(component) > 1:
            common = set.intersection(*(tokens[p] for p in component))
            clusters.append({"cluster_id": f"cluster-{len(clusters) + 1:03d}",
                             "label": sorted(common)[0] if common else component[0],
                             "member_phrases": sorted(component), "cluster_kind": "term_cluster"})
    return clusters
