"""Keyless Jev SEO rule audit over the hosted service's bounded safe fetcher.

Jev's parser and rule engine are reused; network access stays with our DNS-pinned,
robots-aware transport. Site-wide rules requiring Jev's broader probes are excluded.
"""
from __future__ import annotations

import re
from urllib.parse import urlsplit

from jevseo import checks, parse

from seo_engine.envelope import utc_now
from seo_engine.errors import PolicyRefusal
from seo_engine.hosted_fetch import PublicCrawler, public_url, site_host


# Only rules whose evidence is present in the bounded page fetch are reported.
# In particular, a missing sitemap or llms.txt is not inferred from an absent probe.
PAGE_RULES = frozenset({
    "redirect_chains", "noindex", "canonical_missing",
    "canonical_elsewhere", "title_missing", "title_duplicate", "title_length",
    "multiple_titles", "meta_missing", "meta_duplicate", "h1_missing",
    "h1_multiple", "heading_skips", "lang_missing", "viewport_missing",
    "thin_content", "duplicate_content", "images_alt", "images_dimensions",
    "no_structured_data", "jsonld_errors", "schema_required",
    "faq_rich_result_limited", "og_missing", "hreflang_issues",
    "hsts_missing", "security_headers", "mixed_content", "favicon_missing",
    "generic_anchors",
})
SKIP_ROUTE = re.compile(r"(?:^|/)(?:logout|signout|delete|remove|unsubscribe|checkout|cart|api|admin|account|login)(?:/|$)")
SKIP_EXT = re.compile(r"\.(?:pdf|png|jpg|jpeg|svg|gif|webp|zip|css|js|xml|json|mp4|woff2?)$")


def validate_input(payload: object) -> dict:
    if not isinstance(payload, dict) or set(payload) - {"url", "max_pages"}:
        raise ValueError("Expected url and optional max_pages")
    try:
        url = public_url(payload.get("url"))
    except PolicyRefusal as exc:
        raise ValueError(str(exc)) from exc
    max_pages = payload.get("max_pages", 3)
    if type(max_pages) is not int or not 1 <= max_pages <= 5:
        raise ValueError("max_pages must be an integer between 1 and 5")
    return {"url": url, "max_pages": max_pages}


def run_jev_audit(inputs: dict, crawler: PublicCrawler | None = None) -> dict:
    crawler = crawler or PublicCrawler()
    target = inputs["url"]
    host = site_host(target)
    queue = [target]
    seen: set[str] = set()
    pages: list[dict] = []
    while queue and len(pages) < inputs["max_pages"]:
        url = queue.pop(0)
        if url in seen:
            continue
        seen.add(url)
        fetched = crawler.page(url)
        final_url = fetched["final_url"]
        seen.add(final_url)
        page = {"url": final_url, "status": fetched["status"],
                "error": fetched["error"], "kind": "page", "depth": 0 if not pages else 1,
                "redirect_chain": fetched["redirect_chain"], "headers": fetched["headers"],
                "x_robots": fetched["headers"].get("x-robots-tag"),
                "robots_status": fetched["robots_status"], "fetched_at": utc_now()}
        if fetched["html"] is not None:
            try:
                parsed = parse.parse_page(final_url, fetched["html"], host)
                page.update(parsed)
                page["bytes"] = len(fetched["html"].encode("utf-8"))
                for link in parsed["links_internal"]:
                    try:
                        candidate = public_url(link["url"])
                    except PolicyRefusal:
                        continue
                    path = urlsplit(candidate).path.lower()
                    if (site_host(candidate) == host and candidate not in seen and candidate not in queue
                            and len(queue) < 10 and not SKIP_ROUTE.search(path) and not SKIP_EXT.search(path)):
                        queue.append(candidate)
            except (ValueError, TypeError, RecursionError):
                page["error"] = "parse_failed"
        pages.append(page)

    # The upstream rule engine expects crawl-wide fields. Neutral values here
    # cannot become findings because only observed page rules are retained.
    site = {"pages": pages, "final_url": pages[0]["url"] if pages else target,
            "origin": f"{urlsplit(target).scheme}://{urlsplit(target).netloc}",
            "https": target.startswith("https:"),
            "robots": {"present": True, "url": "", "status": None, "search_bots": {},
                       "ai_bots": {}, "disallow_all": False},
            "sitemaps": {"files": [], "urls": []},
            "probes": {"not_found_status": None, "host_variant": {"host": "", "status": None,
                       "redirect_status": None, "redirects_to_canonical_host": True},
                       "http_to_https": True, "llms_txt": True},
            "link_status": {p["url"]: p["status"] for p in pages}, "external_status": {}}
    home_extracted = bool(pages and pages[0].get("word_count") is not None)
    home_rules = {"no_structured_data", "hsts_missing", "security_headers", "favicon_missing"}
    findings = [f for f in checks.run_checks(site)
                if f["id"] in PAGE_RULES and (home_extracted or f["id"] not in home_rules)] if pages else []
    # Expose bounded public-page facts for a model or human reviewer, never full HTML.
    compact = []
    for p in pages:
        item = {k: p.get(k) for k in ("url", "status", "error", "robots_status", "fetched_at",
                                      "title", "meta_description", "canonical", "h1", "word_count", "schema_types")}
        item["supporting_headings"] = [" ".join(h.split())[:120] for level in ("h3", "h2")
                                       for h in (p.get(level) or [])[:6]
                                       if isinstance(h, str) and h.strip() and "|" not in h][:12]
        excerpt = p.get("text_excerpt")
        item["text_excerpt"] = " ".join(excerpt.split())[:600] if isinstance(excerpt, str) else ""
        compact.append(item)
    extracted = sum(p.get("word_count") is not None for p in pages)
    return {"status": "unavailable" if not extracted else "partial" if extracted < len(pages) else "complete",
            "operation": "jev_free_audit", "target": target, "collected_at": utc_now(),
            "source": {"project": "AgriciDaniel/jev-seo", "revision": "55a184a3b0d09565a4c84268f725a47784e62528",
                       "modules": ["jevseo.parse", "jevseo.checks"], "mode": "keyless_deterministic_rules"},
            "coverage": {"attempted": len(pages), "extracted": extracted, "max_pages": inputs["max_pages"],
                         "requests_used": crawler.requests, "evaluated_rules": sorted(PAGE_RULES)},
            "pages": compact, "findings": findings,
            "unavailable": ["jev_semantic_judgments", "pagespeed_insights", "dataforseo", "site_wide_probe_rules",
                            "javascript_rendered_html", "measured_rankings", "full_site_crawl"],
            "limitations": ["Only a bounded raw-HTML sample and page rules are assessed.",
                            "Heuristic findings require editorial review; findings do not predict rankings.",
                            "No TypeSafe, DataForSEO, or LLM key is used."]}
