"""Evidence-led backlink and local listing analysis; this module performs no network I/O."""
from __future__ import annotations

from urllib.parse import urlsplit
from typing import Any
from html.parser import HTMLParser


class _BaseDetector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.present = False

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "base" and any(k.lower() == "href" for k, _ in attrs):
            self.present = True

from seo_engine.html_parse import parse_html_with_rel


def _host(url: str) -> str:
    parsed = urlsplit(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("Expected an HTTP(S) URL without userinfo")
    return parsed.hostname.lower().rstrip(".")


def classify_page(source_url: str, target_url: str, *, html: str | None = None,
                  status: int | None = None, redirects: list[str] | None = None,
                  prospect: bool = False, retrieved_at: str | None = None,
                  failure: str | None = None) -> dict[str, Any]:
    """Inspect a supplied final response, retaining href and redirect evidence.

    `redirects` is the ordered chain including the final document URL. The caller
    is responsible for collecting it under fetch policy; no URL is requested here.
    """
    _host(source_url)
    target_host = _host(target_url)
    chain = list(redirects or [])
    for url in chain:
        _host(url)
    if chain and chain[0] != source_url:
        raise ValueError("Redirect chain must begin at source URL")
    final_url = chain[-1] if chain else source_url
    result = {"source_url": source_url, "final_url": final_url, "target_url": target_url,
              "http_status": status, "redirect_chain": chain, "retrieved_at": retrieved_at,
              "links": [], "class": "unknown", "failure": failure}
    if failure or html is None or status is None or not 200 <= status < 300:
        return result
    detector = _BaseDetector()
    detector.feed(html)
    if detector.present:
        result["failure"] = "base_href_resolution_unavailable"
        return result
    try:
        links = parse_html_with_rel(html or "<html></html>", final_url)["links"]
    except (ValueError, TypeError):
        result["failure"] = "html_parse_failed"
        return result
    for link in links:
        try:
            matches = _host(link["href"]) == target_host
        except ValueError:
            matches = False
        if matches:
            result["links"].append({"href": link["href"], "anchor": link.get("text"), "rel": link.get("rel", [])})
    if result["links"]:
        result["class"] = "observed_link_via_redirect" if chain and final_url != source_url else "observed_link"
    else:
        result["class"] = "prospect" if prospect else "no_link"
    return result


def prospect_queries(*, business: str, locality: str, entity: str, partners: list[str] | None = None) -> list[str]:
    """Generate at most five search suggestions, never search results."""
    queries = [f'{business} {locality}', f'{entity} {locality} directory',
               f'{entity} {locality} community']
    queries += [f'{partner} {locality} {entity}' for partner in (partners or [])]
    return list(dict.fromkeys(q.strip() for q in queries if q.strip()))[:5]


def import_candidates(*, operator_rows: list[dict[str, Any]] | None = None,
                      gsc_result: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    """Import leads only; neither an operator list nor a GSC domain proves an href."""
    candidates = []
    for row in operator_rows or []:
        url = row.get("url")
        _host(url)
        candidates.append({"url": url, "class": "prospect", "evidence": row.get("evidence"),
                           "source": "operator", "fixture": row.get("fixture", False)})
    if gsc_result and gsc_result.get("status") == "ok":
        for row in gsc_result.get("unknown_fields", {}).get("links", []):
            candidates.append({"url": None, "linking_domain": row["linking_domain"],
                               "target_url": row.get("target_page"), "class": "unknown",
                               "source": "gsc_export", "fixture": row.get("fixture", False),
                               "evidence": "GSC Links export; source page and href not supplied"})
    return candidates


def review_candidate(page: dict[str, Any], *, relevance_evidence: str | None,
                     business: str, listing_facts: dict[str, str] | None = None,
                     confirmed_facts: dict[str, str] | None = None) -> dict[str, Any]:
    """Build a transparent review note; the score measures evidence, not authority."""
    reasons = []
    if relevance_evidence:
        reasons.append("Operator supplied relevance evidence: " + relevance_evidence)
    if page["class"] == "prospect":
        reasons.append("Fetched page has no observed target href")
    score = len(reasons)
    inconsistencies = []
    for key in ("name", "address", "phone"):
        left, right = (listing_facts or {}).get(key), (confirmed_facts or {}).get(key)
        if left and right and left.strip().casefold() != right.strip().casefold():
            inconsistencies.append({"field": key, "listing": left, "confirmed": right,
                                    "note": "Review discrepancy; no correction assumed."})
    draft = None
    if page["class"] == "prospect" and relevance_evidence and business:
        draft = (f"Hello, I noticed your page at {page['final_url']}. "
                 f"Would you consider reviewing {business} for inclusion? "
                 "Please let us know your listing criteria. Thank you.")
    return {"page": page, "evidence_score": score, "score_reasons": reasons,
            "listing_inconsistencies": inconsistencies, "outreach_draft": draft,
            "outreach_status": "draft_only" if draft else "unavailable"}


def build_report(*, responses: list[dict[str, Any]], execution_mode: str,
                 queries: list[str] | None = None, operator_rows: list[dict[str, Any]] | None = None,
                 gsc_payload: dict[str, Any] | None = None,
                 review_inputs: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    """Derive report records exclusively from supplied response evidence.

    Each response must explicitly declare fixture provenance. This consumer does
    not fetch or authenticate responses; imported live evidence is operator supplied.
    """
    if execution_mode not in {"fixture", "offline_import"}:
        raise ValueError("Only fixture or offline_import is supported")
    pages = []
    for row in responses:
        if type(row.get("fixture")) is not bool:
            raise ValueError("Each response requires a boolean fixture provenance flag")
        if execution_mode == "offline_import" and row["fixture"]:
            raise ValueError("Fixture response cannot be represented as offline observed data")
        if not isinstance(row.get("retrieved_at"), str) or not row["retrieved_at"].strip():
            raise ValueError("Each response requires a retrieval date")
        page = classify_page(row["source_url"], row["target_url"], html=row.get("html"),
                             status=row.get("status"), redirects=row.get("redirects"),
                             prospect=row.get("prospect", False), retrieved_at=row["retrieved_at"],
                             failure=row.get("failure"))
        page["fixture"] = execution_mode == "fixture" or row["fixture"]
        page["evidence_id"] = row.get("id")
        pages.append(page)
    from seo_engine.providers.gsc_export import parse_gsc_export
    for row in operator_rows or []:
        if type(row.get("fixture")) is not bool or (execution_mode == "offline_import" and row["fixture"]):
            raise ValueError("Operator leads require compatible boolean fixture provenance")
    if gsc_payload is not None:
        if type(gsc_payload.get("fixture")) is not bool or (execution_mode == "offline_import" and gsc_payload["fixture"]):
            raise ValueError("GSC imports require compatible boolean fixture provenance")
        for item in gsc_payload.get("links", []):
            if type(item.get("fixture", gsc_payload["fixture"])) is not bool or (execution_mode == "offline_import" and item.get("fixture", False)):
                raise ValueError("GSC link fixture provenance is incompatible")
    gsc = parse_gsc_export(gsc_payload, fixture=execution_mode == "fixture") if gsc_payload is not None else None
    candidates = import_candidates(operator_rows=operator_rows, gsc_result=gsc)
    if execution_mode == "fixture":
        for candidate in candidates:
            candidate["fixture"] = True
    reviews = []
    for item in review_inputs or []:
        if type(item.get("fixture")) is not bool or (execution_mode == "offline_import" and item["fixture"]):
            raise ValueError("Review inputs require compatible boolean fixture provenance")
        page = next((p for p in pages if p["source_url"] == item.get("source_url")), None)
        if page is None:
            raise ValueError("Review input must reference a supplied page")
        reviews.append(review_candidate(page, relevance_evidence=item.get("relevance_evidence"),
                                        business=item.get("business") or "",
                                        listing_facts=item.get("listing_facts"),
                                        confirmed_facts=item.get("confirmed_facts")))
    unavailable = ["domain authority", "complete backlink index", "paid backlink provider", "outreach sending"]
    if not candidates:
        unavailable.append("candidate imports: no operator or GSC evidence supplied")
    if not reviews:
        unavailable.append("candidate reviews: no review inputs supplied")
    return {"artifact_type": "backlink_opportunities", "execution_mode": execution_mode,
            "queries": (queries or [])[:5], "pages": pages, "candidates": candidates, "reviews": reviews,
            "coverage": "Only supplied responses; not a complete backlink index.",
            "unavailable": unavailable,
            "limitations": ["Responses and provenance are supplied by the operator, not independently fetched.",
                            "GSC Links exports are samples and do not verify a current page href.",
                            "Scores describe supplied evidence, not link quality or ranking impact."]}


if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description="Build an offline backlink report from supplied responses")
    parser.add_argument("input", type=Path, help="JSON array of responses with provenance")
    parser.add_argument("output", type=Path)
    parser.add_argument("--mode", choices=("fixture", "offline_import"), default="fixture")
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    if isinstance(data, list):
        data = {"responses": data}
    report = build_report(execution_mode=args.mode, **data)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
