"""Evidence-only search discovery. Input classifications are explicitly attributed."""
from __future__ import annotations

import re
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit
from seo_engine.policy import assert_safe_fetch_url
from seo_engine.errors import PolicyRefusal

LABELS = {"business_competitor", "search_competitor", "directory_or_referral", "content_competitor", "unrelated"}


def generate_queries(*, business="", service="", locality="", problem="", intent="", language=""):
    """Generate at most five search hypotheses, preserving requested geography/language."""
    phrases = [service, business, problem, f"{intent} {service}".strip()]
    queries = []
    for phrase in phrases:
        query = " ".join(x.strip() for x in (phrase, locality) if x and x.strip())
        if query and query not in [q["query"] for q in queries]:
            queries.append({"query": query, "locality": locality, "language": language})
    return queries[:5]


def canonical_url(url):
    p = assert_safe_fetch_url(url)
    query = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
             if not k.lower().startswith("utm_") and k.lower() not in {"gclid", "fbclid"}]
    host = p.hostname.lower()
    port = p.port
    netloc = host if port is None or (p.scheme == "https" and port == 443) or (p.scheme == "http" and port == 80) else f"{host}:{port}"
    return urlunsplit((p.scheme.lower(), netloc, p.path or "/", urlencode(sorted(query)), ""))


_STOP = {"the", "for", "in", "to", "where", "best", "and", "of", "a", "old", "used", "local", "near", "me"}
_ALIASES = {"mysore": "mysuru", "bangalore": "bengaluru", "bakeries": "bakery", "bakes": "bakery", "clothing": "clothes", "donate": "donation", "donating": "donation", "recycling": "recycle", "textiles": "textile", "loaves": "bread"}


def _terms(text):
    return {_ALIASES.get(x, x) for x in re.findall(r"[a-z0-9]+", text.lower()) if x not in _STOP and len(x) > 2}


def classify(row):
    """Conservative lexical hypotheses; result text is evidence, not verified fact."""
    title = str(row.get("title") or "")
    snippet = str(row.get("snippet") or "")
    query = str(row.get("query") or "")
    if not title or not query:
        return "unclassified", "insufficient query or title evidence"
    text = (title + " " + snippet).lower()
    overlap = (_terms(title + " " + snippet) & _terms(query)) - {"mysuru", "bengaluru"}
    if not overlap:
        return "unrelated", "no sector term overlap in title or snippet"
    if re.search(r"\b(directory|listing|listings|bakeries)\b", text):
        return "directory_or_referral", "directory or listings wording"
    if re.search(r"\b(tips|guide|recipe|how to|blog|ideas)\b", text):
        return "content_competitor", "informational wording with query overlap"
    if re.search(r"\b(bakery|bakes|donat\w*\s+(?:used |old )?(?:clothes|clothing|textiles))\b", text):
        return "business_competitor", "business or direct service wording with query overlap"
    return "search_competitor", "query term overlap; business relationship uncertain"


def discover(packet, own_url, *, session=None):
    """Normalize provider records; classification is an attributed input, never inferred fact.

    URLs are syntactically safety checked, not fetched; downstream must verify before analysis.
    """
    if session is not None:
        from seo_engine.providers.discovery_http import DiscoverySession
        if not isinstance(session, DiscoverySession) or (isinstance(packet, dict) and packet.get("session_id") not in (None, session.run_id)):
            raise PolicyRefusal("Discovery packet and session must belong to the same run")
    own_host = assert_safe_fetch_url(own_url).hostname.lower()
    kind = packet.get("kind") if isinstance(packet, dict) else None
    if kind not in {"fixture", "import", "local_agent", "manual", "searxng"} or not isinstance(packet.get("results"), list):
        return {"status": "partial", "source": kind or "unknown", "results": [], "errors": ["malformed packet"], "discovery_performed": False}
    results, errors, seen_urls, seen_hosts = [], list(packet.get("errors") or []), set(), set()
    for row in packet["results"]:
        if not isinstance(row, dict) or not isinstance(row.get("url"), str):
            errors.append("malformed result")
            continue
        try:
            canonical = canonical_url(row["url"])
            host = assert_safe_fetch_url(canonical).hostname.lower()
        except (PolicyRefusal, ValueError):
            errors.append("unsafe or malformed result URL refused")
            continue
        own = host == own_host or host.endswith("." + own_host)
        duplicate = canonical in seen_urls or host in seen_hosts
        label, reason = classify(row)
        if own:
            label, reason = "own_host", "own host"
        elif duplicate:
            label, reason = "duplicate", "previous relevant candidate on host"
        if label in LABELS - {"unrelated"}:
            seen_urls.add(canonical)
            seen_hosts.add(host)
        position = row.get("position")
        if isinstance(position, bool) or not isinstance(position, int) or position < 1:
            position = None
        results.append({"url": row["url"], "canonical_url": canonical, "title": row.get("title", ""),
                        "snippet": row.get("snippet", ""), "query": row.get("query"),
                        "locality": row.get("locality", packet.get("locality")),
                        "language": row.get("language", packet.get("language")),
                        "source": packet.get("source", kind), "observed_at": row.get("observed_at", packet.get("observed_at")),
                        "position": position, "classification": label,
                        "classification_basis": "lexical hypothesis" if label in LABELS else "host rule" if label in {"own_host", "duplicate"} else "insufficient evidence",
                        "reason": reason, "candidate": label in LABELS - {"unrelated"}, "eligible": False,
                        "url_verification": "not_fetched", "session_id": session.run_id if session else None})
    if session is not None:
        for result in results:
            if result["candidate"]:
                session.register(result, own_url)
    return {"status": "partial" if errors else "ok", "source": packet.get("source", kind), "results": results,
            "errors": errors, "discovery_performed": kind != "manual"}


def analysis_urls(discovery, *, session=None):
    """Return only unchanged candidates with verification recorded in trusted run state."""
    from seo_engine.providers.discovery_http import DiscoverySession
    if not isinstance(session, DiscoverySession):
        raise PolicyRefusal("A discovery session is required")
    urls = []
    for row in discovery.get("results", []):
        try:
            session.candidate(row, require_verified=True)
        except (PolicyRefusal, AttributeError, TypeError):
            continue
        urls.append(row["url"])
    return urls
