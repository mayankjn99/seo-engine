"""Bounded, DNS-pinned HTTP transport for the authenticated hosted analysis API.

The older CLI fetch path is deliberately not used: preflight resolution followed
by urllib's second lookup would allow DNS rebinding on a public service.
"""
from __future__ import annotations

import http.client
import ipaddress
import queue
import socket
import ssl
import threading
import time
from dataclasses import dataclass
from urllib.parse import urljoin, urlsplit, urlunsplit
from urllib.robotparser import RobotFileParser

from seo_engine.errors import PolicyRefusal
from seo_engine.policy import assert_safe_fetch_url, sitemap_urls_from_robots

USER_AGENT = "seo-engine/0.1"
MAX_REQUESTS = 20
MAX_REDIRECTS = 2
MAX_HTML_BYTES = 384 * 1024
MAX_ROBOTS_BYTES = 64 * 1024
RUN_SECONDS = 24
REQUEST_SECONDS = 5
MIN_HOST_DELAY = 1.0
_RESOLVER_SLOTS = threading.BoundedSemaphore(2)


@dataclass
class Response:
    status: int
    headers: dict[str, str]
    body: str


def public_url(value: str) -> str:
    if (not isinstance(value, str) or not value or len(value) > 2048 or
            any(c.isspace() or ord(c) < 32 or ord(c) > 126 for c in value) or "\\" in value):
        raise PolicyRefusal("Invalid public URL")
    try:
        p = assert_safe_fetch_url(value)
        port = p.port or (443 if p.scheme == "https" else 80)
        host = p.hostname or ""
        if (p.scheme, port) not in {("https", 443), ("http", 80)} or p.query or p.fragment or "@" in p.netloc:
            raise ValueError
        if host.endswith('.') or '.' not in host or any(c not in "abcdefghijklmnopqrstuvwxyz0123456789.-" for c in host):
            raise ValueError
        try:
            literal = ipaddress.ip_address(host)
        except ValueError:
            literal = None
        if literal is not None and (not literal.is_global or literal.is_multicast or literal.is_reserved):
            raise ValueError
        return urlunsplit((p.scheme, host, p.path or "/", "", ""))
    except (ValueError, PolicyRefusal) as exc:
        raise PolicyRefusal("Only public ASCII HTTP(S) page URLs, standard ports, no query, fragment or credentials") from exc


def site_host(url: str) -> str:
    return (urlsplit(url).hostname or "").removeprefix("www.")


def _remaining(deadline: float) -> float:
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise TimeoutError("Analysis time budget exhausted")
    return remaining


def _resolve(host: str, port: int, deadline: float) -> tuple[str, int]:
    # DNS is synchronous in the standard library. Bound both wait time and the
    # number of outstanding DNS calls; blocked system resolvers cannot pile up.
    if not _RESOLVER_SLOTS.acquire(blocking=False):
        raise TimeoutError("DNS resolver busy")
    results: queue.Queue = queue.Queue(maxsize=1)

    def lookup() -> None:
        try:
            results.put(socket.getaddrinfo(host, port, type=socket.SOCK_STREAM))
        except Exception:
            results.put(None)
        finally:
            _RESOLVER_SLOTS.release()

    threading.Thread(target=lookup, daemon=True).start()
    try:
        records = results.get(timeout=_remaining(deadline))
    except queue.Empty as exc:
        raise TimeoutError("DNS resolution timed out") from exc
    if not records:
        raise PolicyRefusal("DNS resolution failed")
    ips = [ipaddress.ip_address(row[4][0]) for row in records]
    if any(not ip.is_global or ip.is_multicast or ip.is_reserved or ip.is_loopback for ip in ips):
        raise PolicyRefusal("DNS returned a non-public address")
    # Hosted P0 connects only over IPv4. Reject IPv6-only hosts rather than
    # permit transition/NAT64 destinations whose effective address is unclear.
    ipv4 = sorted(str(ip) for ip in ips if ip.version == 4)
    if not ipv4:
        raise PolicyRefusal("No public IPv4 address available")
    return ipv4[0], port


def _request(url: str, max_bytes: int, deadline: float) -> Response:
    url = public_url(url)
    p = urlsplit(url)
    host = p.hostname or ""
    endpoint = _resolve(host, 443 if p.scheme == "https" else 80, deadline)
    # Connect to the validated numeric IPv4 address directly, never re-resolve
    # or use environment proxies, cookies, caller headers or credentials.
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    active = [sock]

    def abort() -> None:
        for item in active:
            try:
                item.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            item.close()

    timer = threading.Timer(_remaining(deadline), abort)
    timer.daemon = True
    timer.start()
    conn = http.client.HTTPConnection(host, timeout=_remaining(deadline))
    try:
        sock.settimeout(_remaining(deadline))
        sock.connect(endpoint)
        if p.scheme == "https":
            tls = ssl.create_default_context().wrap_socket(sock, server_hostname=host, do_handshake_on_connect=False)
            active.append(tls)
            tls.settimeout(_remaining(deadline))
            tls.do_handshake()
            conn.sock = tls
        else:
            conn.sock = sock
        conn.request("GET", p.path or "/", headers={"Host": host, "User-Agent": USER_AGENT,
                     "Accept": "text/html,application/xhtml+xml,text/plain", "Accept-Encoding": "identity",
                     "Connection": "close"})
        response = conn.getresponse()
        headers = {key.lower(): val for key, val in response.getheaders()}
        if response.status != 200:
            return Response(response.status, headers, "")
        if headers.get("content-encoding", "identity").lower() != "identity":
            raise PolicyRefusal("Compressed responses unsupported")
        length = headers.get("content-length")
        if length is not None and int(length) > max_bytes:
            raise PolicyRefusal("Response exceeds byte budget")
        body = response.read(max_bytes + 1)
        if len(body) > max_bytes:
            raise PolicyRefusal("Response exceeds byte budget")
        _remaining(deadline)
        return Response(response.status, headers, body.decode("utf-8", errors="replace"))
    finally:
        timer.cancel()
        conn.close()
        abort()


class PublicCrawler:
    def __init__(self, transport=None):
        self.transport = transport or _request
        self.deadline = time.monotonic() + RUN_SECONDS
        self.requests = 0
        self.last: dict[str, float] = {}
        self.robots: dict[str, tuple[str, str]] = {}
        self.stopped: set[str] = set()

    def _get(self, url: str, max_bytes: int) -> Response:
        host = site_host(url)
        if host in self.stopped:
            raise PolicyRefusal("Host paused after overload or rate limit")
        if self.requests >= MAX_REQUESTS:
            raise PolicyRefusal("Request budget exhausted")
        delay = MIN_HOST_DELAY - (time.monotonic() - self.last.get(host, 0.0))
        if delay > 0:
            if delay >= _remaining(self.deadline):
                raise TimeoutError("Analysis time budget exhausted")
            time.sleep(delay)
        deadline = min(self.deadline, time.monotonic() + REQUEST_SECONDS)
        _remaining(deadline)
        self.requests += 1
        try:
            response = self.transport(url, max_bytes, deadline)
        finally:
            self.last[host] = time.monotonic()
        if response.status in {429, 503}:
            self.stopped.add(host)
        return response

    def _redirect(self, initial: str, current: str, response: Response) -> str | None:
        if response.status not in {301, 302, 303, 307, 308}:
            return None
        location = response.headers.get("location")
        if not location:
            raise PolicyRefusal("Redirect location missing")
        nxt = public_url(urljoin(current, location))
        if site_host(initial) != site_host(nxt):
            raise PolicyRefusal("Cross-site redirect refused")
        if current.startswith("https:") and nxt.startswith("http:"):
            raise PolicyRefusal("HTTPS downgrade refused")
        return nxt

    def _robots(self, url: str) -> tuple[str, str]:
        p = urlsplit(url)
        origin = f"{p.scheme}://{p.netloc}"
        if origin in self.robots:
            return self.robots[origin]
        robots_url = origin + "/robots.txt"
        current = robots_url
        result = ("unavailable", "")
        try:
            for _ in range(MAX_REDIRECTS + 1):
                response = self._get(current, MAX_ROBOTS_BYTES)
                nxt = self._redirect(robots_url, current, response)
                if nxt:
                    current = nxt
                    continue
                if response.status == 200 and "text/plain" in response.headers.get("content-type", "").lower():
                    result = ("observed", response.body)
                elif response.status in {404, 410}:
                    result = ("not_found", "")
                break
        except (OSError, ValueError, PolicyRefusal, http.client.HTTPException):
            pass
        self.robots[origin] = result
        return result

    def page(self, url: str) -> dict:
        current = public_url(url)
        chain = []
        record = {"url": url, "final_url": current, "status": None, "robots_status": "unavailable",
                  "redirect_chain": chain, "html": None, "error": None, "headers": {}, "sitemaps_declared": []}
        try:
            for _ in range(MAX_REDIRECTS + 1):
                record["final_url"] = current
                robots_status, text = self._robots(current)
                record["robots_status"] = robots_status
                record["sitemaps_declared"] = sitemap_urls_from_robots(text)[:5]
                if robots_status == "unavailable":
                    raise PolicyRefusal("Robots unavailable; page not requested")
                if robots_status == "observed":
                    parser = RobotFileParser()
                    parser.parse(text.splitlines())
                    if not parser.can_fetch(USER_AGENT, current):
                        record["robots_status"] = "disallowed"
                        raise PolicyRefusal("Robots disallows page")
                    crawl_delay = parser.crawl_delay(USER_AGENT) or 0
                    delay = crawl_delay - (time.monotonic() - self.last.get(site_host(current), 0.0))
                    if delay > 0:
                        if delay >= _remaining(self.deadline):
                            raise TimeoutError("Robots crawl-delay exceeds remaining budget")
                        time.sleep(delay)
                response = self._get(current, MAX_HTML_BYTES)
                record["status"] = response.status
                record["headers"] = response.headers
                nxt = self._redirect(url, current, response)
                if nxt:
                    chain.append(current)
                    current = nxt
                    continue
                if response.status != 200:
                    record["error"] = f"http_{response.status}"
                elif not any(m in response.headers.get("content-type", "").lower() for m in ("text/html", "application/xhtml+xml")):
                    record["error"] = "non_html_response"
                else:
                    record["html"] = response.body
                if chain:
                    chain.append(current)
                return record
            record["error"] = "redirect_limit"
        except PolicyRefusal as exc:
            record["error"] = str(exc)
        except TimeoutError:
            record["error"] = "timeout"
        except (OSError, ValueError, http.client.HTTPException):
            record["error"] = "network_or_response_error"
        return record
