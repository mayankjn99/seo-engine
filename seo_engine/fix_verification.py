"""Fresh, bounded verification of selected SEO findings after a proposed fix."""
from __future__ import annotations

from seo_engine.errors import PolicyRefusal
from seo_engine.hosted_fetch import public_url, site_host
from seo_engine.jev_audit import run_jev_audit


SUPPORTED_RULES = frozenset({"canonical_missing", "title_duplicate", "meta_duplicate",
                             "h1_missing", "thin_content", "images_dimensions"})
CROSS_PAGE_RULES = frozenset({"title_duplicate", "meta_duplicate"})


def validate_input(payload: object) -> dict:
    if not isinstance(payload, dict) or set(payload) - {"url", "max_pages", "checks"}:
        raise ValueError("Expected url, optional max_pages and checks")
    try:
        url = public_url(payload.get("url"))
    except PolicyRefusal as exc:
        raise ValueError(str(exc)) from exc
    max_pages = payload.get("max_pages", 3)
    if type(max_pages) is not int or not 1 <= max_pages <= 5:
        raise ValueError("max_pages must be an integer between 1 and 5")
    checks = payload.get("checks")
    if not isinstance(checks, list) or not 1 <= len(checks) <= 8:
        raise ValueError("Supply 1 to 8 supported rule checks")
    normalized = []
    for check in checks:
        if not isinstance(check, dict) or set(check) - {"rule_id", "page_url"}:
            raise ValueError("Each check needs rule_id and optional page_url")
        rule = check.get("rule_id")
        if not isinstance(rule, str) or rule not in SUPPORTED_RULES:
            raise ValueError("Unsupported rule_id")
        page_url = check.get("page_url")
        if page_url is not None:
            try:
                page_url = public_url(page_url)
            except PolicyRefusal as exc:
                raise ValueError(str(exc)) from exc
            if site_host(page_url) != site_host(url):
                raise ValueError("Check page_url must be on the target site")
        item = {"rule_id": rule, "page_url": page_url}
        if item in normalized:
            raise ValueError("Duplicate rule check")
        normalized.append(item)
    return {"url": url, "max_pages": max_pages, "checks": normalized}


def run_fix_verification(inputs: dict) -> dict:
    audit = run_jev_audit({"url": inputs["url"], "max_pages": inputs["max_pages"]})
    pages = {p["url"]: p for p in audit["pages"]}
    extracted = {u for u, p in pages.items() if p.get("word_count") is not None and not p.get("error")}
    results = []
    for check in inputs["checks"]:
        rule = check["rule_id"]
        page_url = check["page_url"]
        finding = next((f for f in audit["findings"] if f["id"] == rule and
                        (page_url is None or page_url in f["urls"])), None)
        assessed = ((page_url in extracted if page_url else bool(extracted) and len(extracted) == len(pages))
                    and (rule not in CROSS_PAGE_RULES or len(extracted) >= 2))
        state = "unassessed" if not assessed else "still_observed" if finding else "not_observed_in_sample"
        results.append({"rule_id": rule, "page_url": page_url, "state": state,
                        "finding": finding if state == "still_observed" else None,
                        "observed_at": pages[page_url]["fetched_at"] if page_url in pages else
                                       audit["collected_at"] if page_url is None else None,
                        "reason": ("Affected page was not extracted in this bounded sample, or comparison needs more pages."
                                   if state == "unassessed" else
                                   "The rule remains present in the fresh sample." if state == "still_observed" else
                                   "The rule was not found in the fresh sample; this does not prove a site-wide fix.")})
    assessed_count = sum(r["state"] != "unassessed" for r in results)
    return {"operation": "verify_seo_fixes", "status": "unavailable" if not assessed_count else
            "partial" if assessed_count < len(results) else "complete",
            "status_meaning": "Requested rules were assessed; this does not indicate that fixes passed.",
            "target": inputs["url"], "collected_at": audit["collected_at"],
            "coverage": audit["coverage"], "checks": results,
            "limitations": ["The caller names rules to inspect; only the fresh audit determines their current state.",
                            "Not observed in a bounded sample is not proof of a fix, indexing or ranking improvement.",
                            "No website code or production configuration was changed."]}
