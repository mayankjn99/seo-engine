"""Own-site HTML audit. Issue IDs are engine-owned."""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from typing import Any
from urllib.parse import urljoin, urlparse

from seo_engine.cache import FileCache
from seo_engine.envelope import audit_unavailable_defaults, make_envelope, tool_identity, utc_now
from seo_engine.errors import ConfigError
from seo_engine.extract import looks_like_js_shell
from seo_engine.fetch import fetch_public_text, fetch_urls
from seo_engine.html_parse import duplication_hash, parse_html
from seo_engine.io_util import write_json
from seo_engine.lighthouse import (
    chrome_available,
    lighthouse_available,
    lighthouse_provider_status,
    load_fixture_metrics,
    run_live_lighthouse,
)
from seo_engine.providers.fixture import FixtureStore
from seo_engine.render import render_provider_status, render_url
from seo_engine.schema_validate import validate_instance
from seo_engine.sitemap import (
    expand_fixture_index,
    load_fixture_sitemap,
    load_live_sitemap,
    membership_for,
)
from seo_engine.structured import extract_structured_data
from seo_engine.telemetry import operation_span


def audit_site(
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
    with operation_span(
        operation="audit",
        task_id=f"{run_id}-audit",
        input_value={"urls": urls, "mode": mode, "target": target},
        provider_version="0.1.0",
        count=len(urls),
    ) as span:
        artifact = _audit_site(
            urls,
            mode=mode,
            out_dir=out_dir,
            run_id=run_id,
            config=config,
            fixture_dir=fixture_dir,
            approve_live_fetch=approve_live_fetch,
            no_cache=no_cache,
            target=target,
        )
        span["output_value"] = {
            "page_count": len(artifact.get("pages") or []),
            "partial": bool(artifact.get("_partial")),
            "lab_metric_count": len(artifact.get("lab_metrics") or []),
            "evidence_tag": artifact.get("evidence_tag"),
        }
        span["count"] = len(artifact.get("pages") or [])
        if artifact.get("_partial"):
            span["status"] = "partial"
        return artifact


def _origin_for(urls: list[str], target: str | None) -> str:
    if target:
        parsed = urlparse(target)
        if parsed.scheme and parsed.hostname:
            return f"{parsed.scheme}://{parsed.hostname}/"
        return target
    if urls:
        parsed = urlparse(urls[0])
        if parsed.scheme and parsed.hostname:
            return f"{parsed.scheme}://{parsed.hostname}/"
    return ""


def _load_sitemap_membership(
    *,
    mode: str,
    fixture_dir: Path | None,
    origin: str,
    config: dict[str, Any],
    no_cache: bool,
) -> dict[str, Any]:
    if mode == "fixture":
        if fixture_dir is None:
            raise ConfigError("Fixture audit requires --fixture-dir")
        store = FixtureStore(fixture_dir)
        xml_text = store.sitemap_text()
        source = (store.origin or origin or "") + "sitemap.xml"
        if xml_text and "<sitemapindex" in xml_text.lower():
            return expand_fixture_index(fixture_dir, xml_text, store.origin or origin)
        return load_fixture_sitemap(xml_text, source_url=source)
    budgets = config.get("budgets") or {}
    user_agent = config.get("user_agent") or "seo-engine/0.1"
    timeout = float(budgets.get("timeout_seconds") or 20)
    robots_text = None
    if origin:
        robots = fetch_public_text(
            urljoin(origin, "/robots.txt"),
            user_agent=user_agent,
            timeout=timeout,
            resolve_dns=True,
        )
        if robots.get("ok"):
            robots_text = robots.get("text")
    cache = FileCache(
        Path(config.get("cache_dir") or ".cache/seo-engine"),
        enabled=not no_cache,
        execution_mode=mode if mode in {"live_public", "live_credentialed"} else "live_public",
    )
    return load_live_sitemap(
        origin=origin,
        robots_text=robots_text,
        user_agent=user_agent,
        timeout=timeout,
        cache=cache,
        execution_mode=mode,
        resolve_dns=True,
    )


def _audit_site(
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
    with operation_span(
        operation="fetch",
        task_id=f"{run_id}-fetch",
        input_value={"urls": urls, "mode": mode, "target": target, "caller": "audit"},
        provider_version="0.1.0",
        count=len(urls),
    ) as fetch_span:
        fetch_record = fetch_urls(
            urls,
            mode=mode,
            out_dir=out_dir,
            run_id=run_id,
            config=config,
            fixture_dir=fixture_dir,
            approve_live_fetch=approve_live_fetch,
            no_cache=no_cache,
            target=target,
        )
        coverage = fetch_record.get("coverage") or {}
        fetch_span["output_value"] = {
            "urls_fetched": coverage.get("urls_fetched"),
            "urls_failed": coverage.get("urls_failed"),
            "urls_skipped_robots": coverage.get("urls_skipped_robots"),
        }
        fetch_span["count"] = int(coverage.get("urls_fetched") or 0)
        fetch_span["bytes"] = sum(int(item.get("bytes") or 0) for item in fetch_record.get("fetches") or [])
        fetch_span["cache_hit"] = any(bool(item.get("cache_hit")) for item in fetch_record.get("fetches") or [])
        if int(coverage.get("urls_failed") or 0) or int(coverage.get("urls_skipped_robots") or 0):
            fetch_span["status"] = "partial"
    html_by_url: dict[str, str] = fetch_record.pop("_html_by_url", {})
    collected_at = utc_now()
    origin = _origin_for(urls, target)
    sitemap_info = _load_sitemap_membership(
        mode=mode,
        fixture_dir=fixture_dir,
        origin=origin,
        config=config,
        no_cache=no_cache,
    )
    sitemap_set: set[str] | None = sitemap_info.get("urls") if sitemap_info.get("known") else None
    robots_text = None
    lighthouse_fixture = None
    if mode == "fixture":
        if fixture_dir is None:
            raise ConfigError("Fixture audit requires --fixture-dir")
        store = FixtureStore(fixture_dir)
        robots_text = store.robots_text()
        lighthouse_fixture = store.lighthouse_json()

    issues: list[dict[str, Any]] = []
    pages: list[dict[str, Any]] = []
    technical_pages: list[dict[str, Any]] = []
    structured: list[dict[str, Any]] = []
    link_inventory: list[dict[str, Any]] = []
    hashes: dict[str, list[str]] = defaultdict(list)
    titles: dict[str, list[str]] = defaultdict(list)
    status_by_url = {item["url"]: item.get("http_status") for item in fetch_record["fetches"]}
    render_status = render_provider_status()
    render_required_count = 0
    rendered_count = 0

    def add_issue(issue_id: str, url: str, severity: str, message: str) -> None:
        issues.append(
            {
                "issue_id": issue_id,
                "url": url,
                "severity": severity,
                "message": message,
                "collected_at": collected_at,
                "source_tool": "seo_engine.audit_html",
            }
        )

    if robots_text is None and mode == "fixture":
        add_issue("html.robots.missing", target or (urls[0] if urls else ""), "warning", "robots.txt fixture missing")
    if mode == "fixture" and not sitemap_info.get("known"):
        add_issue("html.sitemap.missing", target or (urls[0] if urls else ""), "warning", "sitemap fixture missing")

    for fetch in fetch_record["fetches"]:
        url = fetch["url"]
        html = html_by_url.get(url)
        in_sitemap = membership_for(url, sitemap_set)
        page_row = {
            "url": url,
            "http_status": fetch.get("http_status"),
            "redirect_chain": fetch.get("redirect_chain") or [],
            "canonical": None,
            "robots_meta": None,
            "title": None,
            "meta_description": None,
            "h1": [],
            "duplication_hash": None,
            "in_sitemap": in_sitemap,
        }
        tech_row = {
            "url": url,
            "canonical": None,
            "canonicals": [],
            "canonical_raw": [],
            "in_sitemap": in_sitemap,
            "sitemap_status": sitemap_info.get("status"),
            "render_status": "fixture" if mode == "fixture" else "raw_only",
            "rendered_vs_raw": "fixture" if mode == "fixture" else "raw_only",
        }
        if fetch.get("error") == "robots_disallow":
            add_issue("html.robots.disallow", url, "info", "URL skipped because robots.txt disallows it")
            pages.append(page_row)
            technical_pages.append(tech_row)
            continue
        if fetch.get("http_status") and int(fetch["http_status"]) >= 400:
            add_issue("html.status.error", url, "error", f"HTTP status {fetch['http_status']}")
        if fetch.get("redirect_chain"):
            add_issue("html.redirect.chain", url, "info", "Redirect chain recorded")
        if not html:
            add_issue("html.fetch.failed", url, "error", fetch.get("error") or "HTML missing")
            pages.append(page_row)
            technical_pages.append(tech_row)
            continue
        try:
            parsed = parse_html(html, url)
        except Exception:
            add_issue("html.parse.failed", url, "error", "HTML could not be parsed")
            pages.append(page_row)
            technical_pages.append(tech_row)
            continue
        title = parsed.get("title")
        description = parsed.get("meta_description")
        canonical = parsed.get("canonical")
        robots_meta = parsed.get("robots_meta")
        h1 = [item["text"] for item in parsed.get("headings") or [] if item.get("level") == 1]
        digest = duplication_hash(parsed.get("visible_text") or html)
        hashes[digest].append(url)
        if title:
            titles[title].append(url)
        visible = parsed.get("visible_text") or ""
        js_shell = looks_like_js_shell(html, visible)
        page_render_status = "fixture" if mode == "fixture" else "raw_only"
        if js_shell:
            render_required_count += 1
            page_render_status = "render_required"
            add_issue("html.render.required", url, "warning", "Raw HTML looks like a JavaScript shell; rendered content was not collected")
            render_result = render_url(url, mode=mode)
            if render_result.get("status") == "ok" and render_result.get("rows"):
                rendered_count += 1
                page_render_status = "rendered"
        page_row.update(
            {
                "canonical": canonical,
                "robots_meta": robots_meta,
                "title": title,
                "meta_description": description,
                "h1": h1,
                "duplication_hash": digest,
            }
        )
        tech_row.update(
            {
                "canonical": canonical,
                "canonicals": parsed.get("canonicals") or [],
                "canonical_raw": parsed.get("canonical_raw") or [],
                "render_status": page_render_status,
                "rendered_vs_raw": "fixture" if mode == "fixture" else ("raw_only" if page_render_status != "rendered" else "rendered_used"),
            }
        )
        pages.append(page_row)
        technical_pages.append(tech_row)
        if not title:
            add_issue("html.title.missing", url, "error", "Title element missing")
        if not description:
            add_issue("html.description.missing", url, "warning", "Meta description missing")
        if not h1:
            add_issue("html.h1.missing", url, "warning", "H1 missing")
        if len(h1) > 1:
            add_issue("html.h1.multiple", url, "warning", "Multiple H1 elements")
        canonical_count = int(parsed.get("canonical_count") or 0)
        if parsed.get("canonical_multiple") or canonical_count > 1:
            add_issue("html.canonical.multiple", url, "warning", "Multiple canonical link tags")
        if parsed.get("canonical_malformed"):
            add_issue("html.canonical.malformed", url, "warning", "Canonical href is malformed")
        if canonical_count == 0:
            add_issue("html.canonical.missing", url, "warning", "Canonical link missing")
        elif canonical and canonical.rstrip("/") != (fetch.get("final_url") or url).rstrip("/"):
            add_issue("html.canonical.mismatch", url, "warning", "Canonical does not match final URL")
        if robots_meta and "noindex" in robots_meta.lower():
            add_issue("html.robots.noindex", url, "warning", "robots meta contains noindex")
        if sitemap_set is not None and in_sitemap is False and fetch.get("error") != "robots_disallow":
            add_issue("html.sitemap.missing_url", url, "info", "Fetched URL is absent from sitemap")
        levels = [item["level"] for item in parsed.get("headings") or []]
        for prev, current in zip(levels, levels[1:]):
            if current > prev + 1:
                add_issue("html.heading.skip", url, "info", f"Heading level skipped from h{prev} to h{current}")
                break
        extract = extract_structured_data(html, url)
        extract.pop("_tool", None)
        structured.append(extract)
        for link in parsed.get("links") or []:
            kind = link.get("kind")
            if kind not in {"internal", "external"}:
                continue
            to_url = link["href"]
            status = status_by_url.get(to_url)
            broken = None
            if kind == "internal" and status is not None:
                broken = int(status) >= 400
            elif kind == "internal" and to_url not in status_by_url:
                # Unknown until fetched; leave null rather than inventing a status.
                broken = None
            if broken:
                add_issue("html.link.broken", url, "warning", f"Internal link target returned error: {to_url}")
            link_inventory.append(
                {
                    "from_url": url,
                    "to_url": to_url,
                    "kind": kind,
                    "status": status if isinstance(status, int) else None,
                    "broken": broken,
                }
            )

    for title, title_urls in titles.items():
        if len(title_urls) > 1:
            for url in title_urls:
                add_issue("html.title.duplicate", url, "warning", f"Duplicate title: {title}")
    for digest, hash_urls in hashes.items():
        if len(hash_urls) > 1:
            for url in hash_urls:
                add_issue("html.duplicate.content", url, "warning", "Duplicate content hash across fetched URLs")

    lab_metrics: list[dict[str, Any]] = []
    unavailable = audit_unavailable_defaults()
    tools = [
        tool_identity("seo_engine.audit_html", "audit", version="0.1.0", invoked_as="python_library"),
        tool_identity(
            "extruct",
            "structured_data",
            version="0.18.0",
            invoked_as="python_library",
        ),
    ]
    limitations = [
        "Lab metrics are not field CWV.",
        "Lighthouse SEO score is a lab category score, not ranking evidence.",
        "Structured-data output is extraction with validation_status not_validated.",
        "SEOnaut concepts informed issue IDs; the SEOnaut app was not run.",
        "Unknown sitemap membership stays null. It is not stored as false.",
    ]
    rendered_vs_raw = "fixture" if mode == "fixture" else "raw_only"
    if rendered_count and rendered_count < len(pages):
        rendered_vs_raw = "mixed"
    elif rendered_count and rendered_count == len([page for page in pages if page.get("http_status")]):
        rendered_vs_raw = "rendered_used"
    exit_partial = False
    lighthouse_status = lighthouse_provider_status()
    lighthouse_detail = {
        "provider_status": lighthouse_status.get("status"),
        "reason": None,
        "lab_vs_field": "lab",
        "field_cwv": "unavailable",
        "inp_invented": False,
    }

    fetched_pages_retained = any(html_by_url.get(item["url"]) for item in fetch_record["fetches"])
    fetch_failed = any(
        (not html_by_url.get(item["url"])) and item.get("error") not in {None, "robots_disallow"}
        for item in fetch_record["fetches"]
    )

    if lighthouse_fixture:
        metric = load_fixture_metrics(
            lighthouse_fixture,
            json_pointer=str((fixture_dir or Path(".")) / "lighthouse-mobile.json"),
        )
        lab_metrics.append(metric)
        tools.append(
            tool_identity(
                "lighthouse-fixture",
                "lighthouse",
                version=metric.get("lighthouse_version"),
                invoked_as="fixture",
            )
        )
        limitations.append("Lab metrics were read from fixture Lighthouse JSON.")
        lighthouse_detail["reason"] = "fixture_json"
        lighthouse_detail["provider_status"] = "fixture"
    elif mode != "fixture" and lighthouse_available() and chrome_available() and urls:
        timeout = float((config.get("budgets") or {}).get("lighthouse_timeout_seconds") or 120)
        live = run_live_lighthouse(urls[0], out_dir / "lighthouse-mobile.json", timeout)
        if live:
            lab_metrics.append(live)
            tools.append(
                tool_identity("lighthouse", "lighthouse", version=live.get("lighthouse_version"), invoked_as="node_subprocess")
            )
            lighthouse_detail["reason"] = "lab_run"
            lighthouse_detail["provider_status"] = "ok"
        else:
            unavailable.append(
                {
                    "field": "lab_metrics",
                    "reason": "tool_not_run",
                    "detail": "Live Lighthouse failed or timed out after the local executable was invoked",
                }
            )
            exit_partial = True
            lighthouse_detail["reason"] = "lighthouse_fetch_or_run_failure"
            lighthouse_detail["provider_status"] = "failed"
            limitations.append("Lighthouse run failure is distinct from a missing provider and from HTML fetch failure.")
    else:
        detail = lighthouse_status.get("detail") or "Lighthouse binary or Chrome unavailable; live lab metrics were not collected"
        if fetch_failed and not fetched_pages_retained:
            detail = "HTML fetch failed; lab metrics unavailable. This is a fetch failure, not only a missing Lighthouse provider."
            lighthouse_detail["reason"] = "html_fetch_failure"
        else:
            lighthouse_detail["reason"] = "provider_unavailable"
            limitations.append("Missing Lighthouse is provider unavailability, not a fetch failure. INP is not invented.")
        unavailable.append(
            {
                "field": "lab_metrics",
                "reason": "tool_not_run",
                "detail": detail,
            }
        )
        tools.append(tool_identity("lighthouse", "lighthouse", version=None, invoked_as="not_run"))
        limitations.append("Live Lighthouse was not run. Fixture JSON is required for lab metric rows.")
        if mode != "fixture":
            exit_partial = True

    if render_status.get("status") != "ok":
        unavailable.append(
            {
                "field": "js_rendered_html",
                "reason": render_status.get("reason") or "tool_not_run",
                "detail": render_status.get("detail"),
            }
        )
        tools.append(tool_identity("playwright", "render", version=None, invoked_as="not_run"))
        limitations.append("Playwright is an optional local extra. A missing browser is unavailable, not a successful render.")
        limitations.append("Optional real browser smoke is deferred. No browser was downloaded.")

    artifact = make_envelope(
        artifact_type="audit_report",
        run_id=run_id,
        execution_mode=mode if mode in {"fixture", "live_public", "live_credentialed"} else "fixture",
        tools=tools,
        coverage=fetch_record["coverage"],
        unavailable_fields=unavailable,
        limitations=limitations,
        target=target,
        urls=urls,
        evidence_tag="fixture" if mode == "fixture" else "verified_source_observation",
        collected_at=collected_at,
    )
    artifact["crawled_urls"] = [item["url"] for item in fetch_record["fetches"] if item.get("html_cache_path")]
    artifact["issues"] = issues
    artifact["pages"] = pages
    artifact["lab_metrics"] = lab_metrics
    artifact["structured_data"] = structured
    artifact["rendered_vs_raw"] = rendered_vs_raw
    artifact["link_inventory"] = link_inventory
    validate_instance(artifact, "audit-report.schema.json")
    write_json(out_dir / "audit-report.json", artifact)

    technical = {
        "schema_version": 1,
        "artifact_type": "technical_report",
        "run_id": run_id,
        "collected_at": collected_at,
        "execution_mode": mode if mode in {"fixture", "live_public", "live_credentialed"} else "fixture",
        "evidence_tag": "fixture" if mode == "fixture" else "verified_source_observation",
        "target": target,
        "pages": technical_pages,
        "sitemap": {
            "status": sitemap_info.get("status"),
            "known": bool(sitemap_info.get("known")),
            "url_count": len(sitemap_set) if sitemap_set is not None else None,
            "error": sitemap_info.get("error"),
            "source_urls": sitemap_info.get("source_urls") or [],
        },
        "lighthouse": lighthouse_detail,
        "render": {
            "status": render_status.get("status"),
            "working": False,
            "playwright_installed": render_status.get("playwright_installed"),
            "browser_present": render_status.get("browser_present"),
            "detail": render_status.get("detail"),
            "coverage": {
                "urls_requested": len(urls),
                "urls_render_required": render_required_count,
                "urls_rendered": rendered_count,
                "urls_raw_only": max(len(urls) - rendered_count, 0),
            },
            "browser_smoke": "deferred",
        },
        "rendered_vs_raw": rendered_vs_raw,
        "limitations": limitations,
    }
    validate_instance(technical, "technical.schema.json")
    write_json(out_dir / "technical.json", technical)
    artifact["_partial"] = exit_partial
    artifact["_technical"] = technical
    return artifact
