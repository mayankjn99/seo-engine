"""Deterministic checks for citations in coding-agent content drafts.

An observed quote proves only that text appeared on a fetched page. It does not
prove the page's claim is true, nor that a paraphrase is entailed by the quote.
"""
from __future__ import annotations

import hashlib
import re

from jevseo.parse import parse_page

from seo_engine.envelope import utc_now
from seo_engine.errors import PolicyRefusal
from seo_engine.hosted_fetch import PublicCrawler, public_url, site_host


IDENTIFIER = re.compile(r"[a-z][a-z0-9-]{0,63}\Z")
NUMBER = re.compile(r"(?<!\w)~?\d[\d,.]*(?:%|[KMB])?(?!\w)", re.IGNORECASE)


def _normalized(value: str) -> str:
    return " ".join(value.casefold().split())


def _numbers(value: str) -> set[str]:
    return {m.group().lstrip("~").replace(",", "").casefold() for m in NUMBER.finditer(value)}


def validate_input(payload: object) -> dict:
    if not isinstance(payload, dict) or set(payload) - {"url", "draft", "claims"}:
        raise ValueError("Expected url, draft and claims")
    try:
        url = public_url(payload.get("url"))
    except PolicyRefusal as exc:
        raise ValueError(str(exc)) from exc
    draft = payload.get("draft")
    if not isinstance(draft, str) or not draft.strip() or len(draft) > 8000:
        raise ValueError("draft must be a nonempty string of at most 8000 characters")
    claims = payload.get("claims")
    if not isinstance(claims, list) or not 1 <= len(claims) <= 8:
        raise ValueError("Supply 1 to 8 claims")
    normalized = []
    ids = set()
    sources = set()
    for item in claims:
        if not isinstance(item, dict) or set(item) != {"id", "text", "source_url", "quote"}:
            raise ValueError("Each claim needs id, text, source_url and quote")
        claim_id, text, quote = item["id"], item["text"], item["quote"]
        if not isinstance(claim_id, str) or not IDENTIFIER.fullmatch(claim_id) or claim_id in ids:
            raise ValueError("Claim IDs must be unique short lowercase identifiers")
        if (not isinstance(text, str) or not isinstance(quote, str) or
                not 8 <= len(text) <= 500 or not 8 <= len(quote) <= 300):
            raise ValueError("Claim and quote lengths are out of bounds")
        try:
            source_url = public_url(item["source_url"])
        except PolicyRefusal as exc:
            raise ValueError(str(exc)) from exc
        if site_host(source_url) != site_host(url):
            raise ValueError("Cited source must be on the target site")
        ids.add(claim_id)
        sources.add(source_url)
        normalized.append({"id": claim_id, "text": text.strip(), "source_url": source_url,
                           "quote": quote.strip()})
    if len(sources) > 3:
        raise ValueError("At most three public source pages may be cited")
    return {"url": url, "draft": draft, "claims": normalized}


def run_claim_check(inputs: dict, crawler: PublicCrawler | None = None) -> dict:
    crawler = crawler or PublicCrawler()
    sources = {}
    for source_url in dict.fromkeys(c["source_url"] for c in inputs["claims"]):
        fetched = crawler.page(source_url)
        record = {"url": source_url, "final_url": fetched["final_url"],
                  "http_status": fetched["status"], "error": fetched["error"],
                  "observed_at": utc_now(), "text": None}
        if fetched["html"] is not None:
            try:
                parsed = parse_page(fetched["final_url"], fetched["html"], site_host(inputs["url"]))
                record["text"] = _normalized(parsed["text_excerpt"]) or None
            except (ValueError, TypeError, RecursionError):
                record["error"] = "parse_failed"
        sources[source_url] = record

    draft_text = _normalized(inputs["draft"])
    claim_results = []
    for claim in inputs["claims"]:
        source = sources[claim["source_url"]]
        quote = _normalized(claim["quote"])
        text = _normalized(claim["text"])
        in_draft = text in draft_text
        observed = source["text"] is not None and quote in source["text"]
        state = ("source_unavailable" if source["text"] is None else
                 "quote_not_observed" if not observed else
                 "claim_not_in_draft" if not in_draft else
                 "exact_claim_observed_review_required" if text in source["text"] else
                 "quote_observed_semantics_unchecked")
        claim_results.append({"id": claim["id"], "state": state,
                              "source_url": claim["source_url"], "observed_at": source["observed_at"],
                              "quote_observed": bool(observed), "claim_present_in_draft": in_draft,
                              "truth_status": "unverified", "human_review_required": True})
    mapped_numbers = set().union(*(_numbers(c["text"]) for c in inputs["claims"]))
    unmapped_numbers = sorted(_numbers(inputs["draft"]) - mapped_numbers)
    issues = any(r["state"] not in {"exact_claim_observed_review_required", "quote_observed_semantics_unchecked"}
                 for r in claim_results) or bool(unmapped_numbers)
    available = any(s["text"] is not None for s in sources.values())
    return {"operation": "check_content_claims", "status": "unavailable" if not available else
            "partial" if issues else "complete",
            "status_meaning": "Deterministic citation checks processed; factual truth and publication remain unverified.",
            "target": inputs["url"], "collected_at": utc_now(),
            "draft_sha256": hashlib.sha256(inputs["draft"].encode()).hexdigest(),
            "coverage": {"sources_attempted": len(sources), "sources_extracted": sum(s["text"] is not None for s in sources.values()),
                         "requests_used": crawler.requests, "claims_checked": len(claim_results)},
            "sources": [{k: s[k] for k in ("url", "final_url", "http_status", "error", "observed_at")}
                        for s in sources.values()],
            "claims": claim_results, "unmapped_numeric_tokens": unmapped_numbers,
            "publication_status": "blocked_pending_human_review", "review_required": True,
            "limitations": ["A matching quote confirms only that words appeared in a bounded public page excerpt.",
                            "Quote matching cannot establish that a paraphrase is supported or that a business claim is true.",
                            "Numbers not mapped to submitted claims are review flags, not proof of falsehood.",
                            "Unsubmitted nonnumeric claims in the draft are not detected by this check.",
                            "No content was published and no website code was changed."]}
