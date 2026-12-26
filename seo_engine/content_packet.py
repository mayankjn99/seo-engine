"""Bounded public-page evidence for a coding agent to draft original content."""
from __future__ import annotations

import hashlib
from urllib.parse import urlsplit

from jevseo.parse import parse_page

from seo_engine.envelope import utc_now
from seo_engine.errors import PolicyRefusal
from seo_engine.extract import looks_like_js_shell
from seo_engine.hosted_fetch import PublicCrawler, public_url, site_host
from seo_engine.jev_audit import SKIP_EXT, SKIP_ROUTE


CHANNELS = frozenset({"article", "linkedin", "reddit", "instagram"})


def validate_input(payload: object) -> dict:
    if not isinstance(payload, dict) or set(payload) - {"url", "max_pages", "channels"}:
        raise ValueError("Expected url, optional max_pages and channels")
    try:
        url = public_url(payload.get("url"))
    except PolicyRefusal as exc:
        raise ValueError(str(exc)) from exc
    max_pages = payload.get("max_pages", 3)
    if type(max_pages) is not int or not 1 <= max_pages <= 5:
        raise ValueError("max_pages must be an integer between 1 and 5")
    channels = payload.get("channels", ["article"])
    if (not isinstance(channels, list) or not channels or len(channels) > 4
            or any(not isinstance(c, str) or c not in CHANNELS for c in channels)
            or len(channels) != len(set(channels))):
        raise ValueError("channels must be a unique nonempty list of article, linkedin, reddit or instagram")
    return {"url": url, "max_pages": max_pages, "channels": channels}


def run_content_packet(inputs: dict, crawler: PublicCrawler | None = None) -> dict:
    crawler = crawler or PublicCrawler()
    target = inputs["url"]
    host = site_host(target)
    queue = [target]
    seen: set[str] = set()
    pages: list[dict] = []
    briefs: list[dict] = []
    while queue and len(pages) < inputs["max_pages"]:
        url = queue.pop(0)
        if url in seen:
            continue
        seen.add(url)
        fetched = crawler.page(url)
        final_url = fetched["final_url"]
        seen.add(final_url)
        observed_at = utc_now()
        record = {"url": final_url, "status": fetched["status"], "error": fetched["error"],
                  "robots_status": fetched["robots_status"], "observed_at": observed_at}
        html = fetched["html"]
        if html is not None:
            try:
                parsed = parse_page(final_url, html, host)
                shell = looks_like_js_shell(html, parsed["text_excerpt"])
                excerpt = " ".join(parsed["text_excerpt"].split())[:1200]
                topic = (parsed["h1"][0] if parsed["h1"] else
                         parsed["h2"][0] if parsed["h2"] else parsed["title"] or "").strip()[:180]
                record.update({"title": parsed["title"], "h1": parsed["h1"][:3],
                               "headings": (parsed["h2"] + parsed["h3"])[:8],
                               "word_count": parsed["word_count"], "looks_like_js_shell": shell,
                               "evidence_excerpt": excerpt})
                record["brief_status"] = ("unavailable_js_shell" if shell else
                                          "insufficient_raw_text" if parsed["word_count"] < 40 else
                                          "eligible" if topic and excerpt else "unavailable_no_topic")
                if record["brief_status"] == "eligible":
                    evidence_id = "page-" + hashlib.sha256(final_url.encode()).hexdigest()[:12]
                    briefs.append({"brief_id": "brief-" + evidence_id, "topic_hypothesis": topic,
                                   "source_url": final_url, "status": "needs_editorial_review",
                                   "evidence": [{"id": evidence_id, "url": final_url,
                                                 "observed_at": observed_at, "excerpt": excerpt}],
                                   "outline": ["Explain the topic using confirmed business facts",
                                               "Answer the visitor's main question",
                                               "Give an accurate next step and link to the relevant site page"],
                                   "limitations": ["A page topic is not measured search demand.",
                                                   "Public page text is observed, not independent verification of business claims."]})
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
                record["error"] = "parse_failed"
        pages.append(record)

    selected = briefs[0] if briefs else None
    draft_tasks = []
    for channel in inputs["channels"]:
        requirements = ["Use only evidence in the selected brief and separately confirmed business facts.",
                        "Cite source URLs and flag claims requiring owner confirmation.",
                        "Produce original wording and request human review before publication."]
        if channel == "reddit":
            requirements.append("Check the chosen community's rules and write a useful non-promotional post; do not auto-post.")
        elif channel == "article":
            requirements.append("Write a helpful article with a clear answer, useful sections and relevant internal link.")
        else:
            requirements.append("Adapt length and tone to the channel; do not claim that social posts directly improve rankings.")
        draft_tasks.append({"channel": channel, "brief_id": selected["brief_id"] if selected else None,
                            "status": "awaiting_coding_agent" if selected else "unavailable_no_supported_brief",
                            "requirements": requirements, "published": False})
    incomplete = any(p.get("error") or p.get("brief_status") != "eligible" for p in pages)
    return {"operation": "content_packet", "status": "unavailable" if not briefs else "partial" if incomplete else "complete",
            "target": target, "collected_at": utc_now(),
            "coverage": {"pages_attempted": len(pages), "briefs": len(briefs),
                         "requests_used": crawler.requests, "max_pages": inputs["max_pages"],
                         "pages_without_brief": sum(p.get("brief_status") != "eligible" for p in pages)},
            "pages": pages, "briefs": briefs, "draft_tasks": draft_tasks,
            "drafts_generated": False,
            "limitations": ["The server collects page evidence and briefs; the coding agent writes drafts using its own model access.",
                            "No ranking, search-demand or audience measurements were collected.",
                            "No business claim is independently verified; an editor must review claims and channel rules."]}
