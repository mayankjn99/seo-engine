"""Adapt Claude SEO's offline keyword discovery to an already audited page.

The vendored module is called only in offline mode. No additional website,
autocomplete, search-provider, paid-API, or model request occurs here.
"""
from __future__ import annotations

import re
from urllib.parse import urlsplit

from seo_engine.vendor.claude_seo_keyword_discover import discover_keywords

_NOISE = frozenset({"shop", "category", "cart", "empty", "total", "estimated",
                    "items", "products", "other", "styles", "things", "friendly"})


def discover_page_keywords(pages: list[dict]) -> dict:
    """Return bounded on-page phrase candidates, never measured keyword claims."""
    sampled = [{"url": page["url"], "status": page.get("status"), "title": page.get("title") or "",
                "h1": page.get("h1") or [], "meta_description": page.get("meta_description") or "",
                "supporting_headings": page.get("supporting_headings") or []}
               for page in pages[:1] if page.get("url") and page.get("status") == 200]
    discovered = discover_keywords({"pages": sampled}, autocomplete=False)
    page = sampled[0] if sampled else {}
    headings = page.get("supporting_headings", [])
    category_nouns = {token for heading in headings for token in re.findall(r"[a-z]{3,}", heading.lower())
                      if (token.endswith("s") or token.endswith("y")) and token not in _NOISE}
    host = urlsplit(page.get("url", "")).hostname or ""
    brand_tokens = set(re.findall(r"[a-z]{3,}", host.split(".")[0]))
    title = page.get("title", "")
    if "".join(re.findall(r"[a-z]{2,}", title.lower())) == host.split(".")[0]:
        brand_tokens.update(re.findall(r"[a-z]{3,}", title.lower()))
    selected = []
    for row in discovered["keywords"]:
        phrase = row["keyword"]
        tokens = phrase.split()
        if (not 2 <= len(tokens) <= 4 or tokens[-1] not in category_nouns or
                any(token in _NOISE or token in brand_tokens for token in tokens)):
            continue
        selected.append({"phrase": phrase, "source_urls": row["urls"][:1],
                         "source": "claude_seo_onsite_ngram", "classification": "unmeasured_candidate",
                         "search_volume": None, "difficulty": None, "ranking": None})
        if len(selected) == 5:
            break
    return {"status": "complete" if selected else "unavailable_no_supported_phrases",
            "pages_sampled": len(sampled), "requests_used": 0, "candidates": selected,
            "source": {"project": "AgriciDaniel/claude-seo", "revision": "16d479239eaa83f1e2da6a2c8ad088f673c7a280",
                       "module": "scripts/keyword_discover.py", "mode": "offline_onsite_only"},
            "limitations": ["Phrases are extracted from this page's headings and metadata, not verified search queries.",
                            "No search volume, ranking, difficulty, or intent was measured."]}
