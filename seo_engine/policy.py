"""Robots, SSRF, budgets, and approval gates."""

from __future__ import annotations

import ipaddress
import socket
from typing import Any
from urllib.parse import urljoin, urlparse
from urllib.robotparser import RobotFileParser

from seo_engine.errors import PolicyRefusal

BLOCKED_HOSTS = {
    "localhost",
    "localhost.localdomain",
    "127.0.0.1",
    "::1",
    "0.0.0.0",
    "metadata.google.internal",
    "metadata.google.com",
}

ALLOWED_PORTS = {None, 80, 443}

METADATA_NETWORKS = (
    ipaddress.ip_network("169.254.169.254/32"),
    ipaddress.ip_network("fd00:ec2::254/128"),
)


def require_live_approval(mode: str, approve_live_fetch: bool, config: dict[str, Any]) -> None:
    if mode == "fixture":
        return
    approved = approve_live_fetch or bool((config.get("approvals") or {}).get("live_public_fetch"))
    if mode == "live_public" and not approved:
        raise PolicyRefusal("Live public fetch requires --approve-live-fetch")
    if mode == "live_credentialed":
        creds = bool((config.get("approvals") or {}).get("credentialed_access"))
        if not creds:
            raise PolicyRefusal("Credentialed mode requires --approve-credentials")


def require_paid_approval(approve_paid: bool, config: dict[str, Any]) -> None:
    approved = approve_paid or bool((config.get("approvals") or {}).get("paid_api"))
    if not approved:
        raise PolicyRefusal("Paid provider requires --approve-paid")
    raise PolicyRefusal("Paid adapters are not implemented in the MVP; refusing rather than inventing rows")


def parse_public_url(url: str) -> Any:
    if not isinstance(url, str) or not url.strip():
        raise PolicyRefusal(f"URL is missing: {url}")
    parsed = urlparse(url.strip())
    if parsed.scheme not in {"http", "https"}:
        raise PolicyRefusal(f"Only http/https URLs are allowed: {url}")
    if parsed.username or parsed.password:
        raise PolicyRefusal(f"URLs with userinfo are refused: {url}")
    host = (parsed.hostname or "").lower()
    if not host:
        raise PolicyRefusal(f"URL host is missing: {url}")
    if parsed.port not in ALLOWED_PORTS:
        raise PolicyRefusal(f"Alternate ports are refused: {url}")
    if host in BLOCKED_HOSTS or host.endswith(".localhost"):
        raise PolicyRefusal(f"Private or loopback host refused: {url}")
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        ip = None
    if ip is not None and _is_blocked_ip(ip):
        raise PolicyRefusal(f"Private or loopback address refused: {url}")
    return parsed


def assert_safe_fetch_url(url: str, *, resolve_dns: bool = False) -> Any:
    """Central URL gate used by fetch, sitemap, Lighthouse, and render adapters."""
    parsed = parse_public_url(url)
    if resolve_dns:
        assert_public_resolved_host(url)
    return parsed


def assert_safe_redirect(source_url: str, target_url: str, *, resolve_dns: bool = False) -> str:
    absolute = urljoin(source_url, target_url)
    assert_safe_fetch_url(absolute, resolve_dns=resolve_dns)
    return absolute


def _is_blocked_ip(ip: ipaddress._BaseAddress) -> bool:
    if (
        ip.is_private
        or ip.is_loopback
        or ip.is_link_local
        or ip.is_multicast
        or ip.is_reserved
        or ip.is_unspecified
    ):
        return True
    if getattr(ip, "is_unique_local", False):
        return True
    for network in METADATA_NETWORKS:
        if ip in network:
            return True
    return False


def assert_public_resolved_host(url: str) -> None:
    parsed = parse_public_url(url)
    host = parsed.hostname
    if host is None:
        raise PolicyRefusal(f"URL host is missing: {url}")
    try:
        infos = socket.getaddrinfo(host, parsed.port or (443 if parsed.scheme == "https" else 80))
    except socket.gaierror as exc:
        raise PolicyRefusal(f"DNS resolution failed for {url}: {exc}") from exc
    for info in infos:
        address = info[4][0]
        ip = ipaddress.ip_address(address)
        if _is_blocked_ip(ip):
            raise PolicyRefusal(f"Resolved private address refused for {url}: {address}")


def robots_status_for(url: str, robots_text: str | None, user_agent: str) -> str:
    if robots_text is None:
        return "robots_unavailable"
    parser = RobotFileParser()
    parser.parse(robots_text.splitlines())
    allowed = parser.can_fetch(user_agent, url)
    return "allowed" if allowed else "disallowed"


def sitemap_urls_from_robots(robots_text: str | None) -> list[str]:
    if not robots_text:
        return []
    found: list[str] = []
    for raw in robots_text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.lower().startswith("sitemap:"):
            value = line.split(":", 1)[1].strip()
            if value:
                found.append(value)
    return found


def enforce_url_budget(count: int, max_urls: int) -> None:
    if count > max_urls:
        raise PolicyRefusal(f"URL budget exceeded: {count} > {max_urls}")
