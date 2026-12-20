"""Fixture and gated live fetch."""

from __future__ import annotations

import ssl
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

from seo_engine.cache import FileCache
from seo_engine.envelope import empty_coverage, make_envelope, tool_identity, utc_now
from seo_engine.errors import ConfigError, PolicyRefusal
from seo_engine.io_util import write_json
from seo_engine.policy import (
    assert_public_resolved_host,
    enforce_url_budget,
    parse_public_url,
    require_live_approval,
    robots_status_for,
)
from seo_engine.providers.fixture import FixtureStore
from seo_engine.schema_validate import validate_instance


def fetch_urls(
    urls: list[str],
    *,
    mode: str,
    out_dir: Path,
    run_id: str,
    config: dict[str, Any],
    fixture_dir: Path | None,
    approve_live_fetch: bool = False,
    no_cache: bool = False,
    target: str | None = None,
) -> dict[str, Any]:
    require_live_approval(mode, approve_live_fetch, config)
    budgets = config.get("budgets") or {}
    enforce_url_budget(len(urls), int(budgets.get("max_urls") or 50))
    user_agent = config.get("user_agent") or "seo-engine/0.1"
    fetches: list[dict[str, Any]] = []
    skipped = 0
    failed = 0
    fetched = 0
    html_by_url: dict[str, str] = {}

    if mode == "fixture":
        if fixture_dir is None:
            raise ConfigError("Fixture mode requires --fixture-dir")
        store = FixtureStore(fixture_dir)
        robots_text = store.robots_text()
        for url in urls:
            parse_public_url(url)
            robots = robots_status_for(url, robots_text, user_agent)
            record = {
                "url": url,
                "final_url": None,
                "retrieved_at": utc_now(),
                "robots_status": "fixture" if robots != "disallowed" else "disallowed",
                "http_status": None,
                "redirect_chain": [],
                "content_type": None,
                "render_mode": "fixture",
                "html_cache_path": None,
                "error": None,
                "cache_hit": False,
                "bytes": None,
            }
            if robots == "disallowed":
                skipped += 1
                record["error"] = "robots_disallow"
                fetches.append(record)
                continue
            page = store.page(url)
            html = store.html_for(url) if page else None
            if page is None or html is None:
                failed += 1
                record["error"] = "missing_fixture"
                record["robots_status"] = robots if robots != "allowed" else "fixture"
                fetches.append(record)
                continue
            html_path = out_dir / "html" / f"{_safe_name(url)}.html"
            html_path.parent.mkdir(parents=True, exist_ok=True)
            html_path.write_text(html, encoding="utf-8")
            record.update(
                {
                    "final_url": page.get("final_url") or url,
                    "http_status": page.get("http_status"),
                    "redirect_chain": page.get("redirect_chain") or [],
                    "content_type": page.get("content_type") or "text/html",
                    "html_cache_path": str(html_path),
                    "bytes": len(html.encode("utf-8")),
                    "robots_status": "fixture",
                }
            )
            html_by_url[url] = html
            fetched += 1
            fetches.append(record)
        tools = [tool_identity("fixture-store", "fetch", invoked_as="fixture")]
        limitations = ["Fixture fetch reads local HTML. No network request was made."]
        evidence = "fixture"
    else:
        cache = FileCache(Path(config.get("cache_dir") or ".cache/seo-engine"), enabled=not no_cache)
        robots_cache: dict[str, str | None] = {}
        last_host_at: dict[str, float] = {}
        timeout = float(budgets.get("timeout_seconds") or 20)
        delay = float(budgets.get("min_delay_seconds") or 1)
        retries = int(budgets.get("max_retries") or 2)
        for url in urls:
            parse_public_url(url)
            assert_public_resolved_host(url)
            host = url.split("/")[2]
            robots_text = robots_cache.get(host)
            if host not in robots_cache:
                robots_url = urljoin(url, "/robots.txt")
                robots_text = _live_get_text(robots_url, user_agent, timeout)
                robots_cache[host] = robots_text
            robots = robots_status_for(url, robots_text, user_agent)
            record = {
                "url": url,
                "final_url": None,
                "retrieved_at": utc_now(),
                "robots_status": robots,
                "http_status": None,
                "redirect_chain": [],
                "content_type": None,
                "render_mode": "raw_html",
                "html_cache_path": None,
                "error": None,
                "cache_hit": False,
                "bytes": None,
            }
            if robots == "disallowed":
                skipped += 1
                record["error"] = "robots_disallow"
                fetches.append(record)
                continue
            cached = cache.get(url, "raw_html", user_agent)
            if cached and cached.get("html"):
                html = cached["html"]
                record.update(
                    {
                        "final_url": cached.get("final_url") or url,
                        "http_status": cached.get("http_status"),
                        "redirect_chain": cached.get("redirect_chain") or [],
                        "content_type": cached.get("content_type"),
                        "html_cache_path": cached.get("html_cache_path"),
                        "bytes": cached.get("bytes"),
                        "cache_hit": True,
                    }
                )
                html_by_url[url] = html
                fetched += 1
                fetches.append(record)
                continue
            elapsed = time.time() - last_host_at.get(host, 0)
            if elapsed < delay:
                time.sleep(delay - elapsed)
            live = _live_fetch(url, user_agent, timeout, retries)
            last_host_at[host] = time.time()
            record.update(live["record"])
            if live["html"] is None:
                failed += 1
                fetches.append(record)
                continue
            html_path = cache.put(
                url,
                "raw_html",
                user_agent,
                {**record, "html": live["html"]},
            )
            record["html_cache_path"] = str(html_path)
            html_by_url[url] = live["html"]
            fetched += 1
            fetches.append(record)
        tools = [tool_identity("urllib", "fetch", invoked_as="python_library")]
        limitations = [
            "Live fetch uses urllib with TLS verification. Trafilatura insecure SSL fallback is disabled.",
            "Playwright render is unused unless a later packet installs it.",
        ]
        evidence = "verified_source_observation"

    coverage = empty_coverage()
    coverage.update(
        {
            "urls_requested": len(urls),
            "urls_fetched": fetched,
            "urls_skipped_robots": skipped,
            "urls_failed": failed,
            "notes": [f"mode={mode}"],
        }
    )
    artifact = make_envelope(
        artifact_type="fetch_record",
        run_id=run_id,
        execution_mode=mode if mode in {"fixture", "live_public", "live_credentialed"} else "fixture",
        tools=tools,
        coverage=coverage,
        unavailable_fields=[],
        limitations=limitations,
        target=target,
        urls=urls,
        evidence_tag=evidence,
    )
    artifact["fetches"] = fetches
    validate_instance(artifact, "fetch-record.schema.json")
    out_dir.mkdir(parents=True, exist_ok=True)
    write_json(out_dir / "fetch-record.json", artifact)
    artifact["_html_by_url"] = html_by_url
    return artifact


def _safe_name(url: str) -> str:
    return "".join(ch if ch.isalnum() else "-" for ch in url)[:120]


def _ssl_context() -> ssl.SSLContext:
    context = ssl.create_default_context()
    context.check_hostname = True
    context.verify_mode = ssl.CERT_REQUIRED
    return context


def _live_get_text(url: str, user_agent: str, timeout: float) -> str | None:
    try:
        request = urllib.request.Request(url, headers={"User-Agent": user_agent})
        with urllib.request.urlopen(request, timeout=timeout, context=_ssl_context()) as response:
            return response.read().decode("utf-8", errors="replace")
    except (urllib.error.URLError, TimeoutError, ValueError):
        return None


def _live_fetch(url: str, user_agent: str, timeout: float, retries: int) -> dict[str, Any]:
    last_error = None
    attempts = retries + 1
    for attempt in range(attempts):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": user_agent})
            with urllib.request.urlopen(request, timeout=timeout, context=_ssl_context()) as response:
                html = response.read().decode("utf-8", errors="replace")
                status = getattr(response, "status", None)
                final_url = response.geturl()
                content_type = response.headers.get("Content-Type")
                return {
                    "html": html,
                    "record": {
                        "final_url": final_url,
                        "http_status": status,
                        "redirect_chain": [url, final_url] if final_url and final_url != url else [],
                        "content_type": content_type,
                        "bytes": len(html.encode("utf-8")),
                        "error": None,
                        "cache_hit": False,
                    },
                }
        except urllib.error.HTTPError as exc:
            last_error = f"http_{exc.code}"
            if 400 <= exc.code < 500:
                return {
                    "html": None,
                    "record": {
                        "final_url": url,
                        "http_status": exc.code,
                        "redirect_chain": [],
                        "content_type": exc.headers.get("Content-Type") if exc.headers else None,
                        "bytes": None,
                        "error": last_error,
                        "cache_hit": False,
                    },
                }
        except (urllib.error.URLError, TimeoutError) as exc:
            last_error = str(exc)
        if attempt < attempts - 1:
            time.sleep(0.5)
    return {
        "html": None,
        "record": {
            "final_url": None,
            "http_status": None,
            "redirect_chain": [],
            "content_type": None,
            "bytes": None,
            "error": last_error or "fetch_failed",
            "cache_hit": False,
        },
    }
