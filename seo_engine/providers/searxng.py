"""Bounded client for an explicitly authorized self-managed SearXNG JSON API.

See https://docs.searxng.org/dev/search_api.html (C0 research, 2026-12-21).
JSON must be enabled by the operator. No bundled server or default endpoint.
"""
from __future__ import annotations

import http.client
import ipaddress
import json
import socket
import ssl
from urllib.parse import urlencode
from seo_engine.errors import PolicyRefusal
from seo_engine.policy import assert_safe_fetch_url

MAX_BODY = 1024 * 1024


def get_resource(endpoint):
    p = assert_safe_fetch_url(endpoint)
    if p.scheme != "https" or p.fragment:
        raise PolicyRefusal("Discovery requests require HTTPS and no fragment")
    infos = socket.getaddrinfo(p.hostname, 443, type=socket.SOCK_STREAM)
    addresses = {info[4][0] for info in infos}
    if not addresses or any(not ipaddress.ip_address(ip).is_global for ip in addresses):
        raise PolicyRefusal("Search endpoint DNS contains non-public address")
    # Connect to the validated address itself, preserving TLS hostname verification.
    sock = socket.create_connection((sorted(addresses)[0], 443), timeout=10)
    tls = None
    try:
        tls = ssl.create_default_context().wrap_socket(sock, server_hostname=p.hostname)
        conn = http.client.HTTPSConnection(p.hostname, timeout=10)
        conn.sock = tls
        path = (p.path or "/") + (("?" + p.query) if p.query else "")
        conn.request("GET", path, headers={"Accept": "application/json", "Host": p.hostname})
        response = conn.getresponse()
        body = response.read(MAX_BODY + 1)
        if len(body) > MAX_BODY:
            raise ValueError("search response too large")
        return {"status": response.status, "body": body.decode("utf-8", errors="replace")}
    finally:
        if tls is not None:
            tls.close()
        sock.close()


def search(endpoint, queries, *, authorized_self_managed=False, transport=None, observed_at=None, session=None):
    if not authorized_self_managed:
        raise PolicyRefusal("Search requires explicit authorization of a self-managed endpoint")
    parsed = assert_safe_fetch_url(endpoint)
    if parsed.scheme != "https" or parsed.query or parsed.fragment:
        raise PolicyRefusal("Search endpoint requires HTTPS and no query or fragment")
    from seo_engine.providers.discovery_http import DiscoverySession
    if not isinstance(session, DiscoverySession):
        raise PolicyRefusal("A discovery session is required")
    session.reserve_queries(len(queries))
    budget = session
    transport = transport or get_resource
    rows, errors = [], []
    for i, item in enumerate(queries):
        try:
            url = endpoint + "?" + urlencode({"q": item["query"], "format": "json", "language": item.get("language") or "all"})
            response = budget.request(url, transport)
            if response.get("status") != 200:
                raise ValueError("search endpoint unavailable")
            payload = json.loads(response["body"])
            if not isinstance(payload, dict) or not isinstance(payload.get("results"), list):
                raise ValueError("malformed search response")
            for result in payload["results"][:10]:
                if not isinstance(result, dict) or not isinstance(result.get("url"), str):
                    errors.append("malformed result")
                    continue
                rows.append({"url": result["url"], "title": result.get("title", ""), "snippet": result.get("content", ""),
                             "position": result.get("position"), "query": item["query"], "locality": item.get("locality"), "language": item.get("language")})
        except (OSError, ValueError, KeyError, TypeError) as exc:
            errors.append(f"search unavailable: {type(exc).__name__}")
            break
    return {"kind": "searxng", "source": "authorized_self_managed_searxng", "observed_at": observed_at, "results": rows, "errors": errors, "requests_used": budget.used, "session_id": session.run_id}
