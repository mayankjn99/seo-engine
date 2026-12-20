"""Own-site HTML audit. Issue IDs are engine-owned."""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

from seo_engine.envelope import audit_unavailable_defaults, make_envelope, tool_identity, utc_now
from seo_engine.errors import ConfigError
from seo_engine.fetch import fetch_urls
from seo_engine.html_parse import duplication_hash, parse_html
from seo_engine.io_util import write_json
from seo_engine.lighthouse import (
    chrome_available,
    lighthouse_available,
    load_fixture_metrics,
    run_live_lighthouse,
)
from seo_engine.providers.fixture import FixtureStore
from seo_engine.schema_validate import validate_instance
from seo_engine.sitemap import sitemap_urls
from seo_engine.structured import extract_structured_data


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
    html_by_url: dict[str, str] = fetch_record.pop("_html_by_url", {})
    collected_at = utc_now()
    sitemap_set: set[str] = set()
    robots_text = None
    lighthouse_fixture = None
    if mode == "fixture":
        if fixture_dir is None:
            raise ConfigError("Fixture audit requires --fixture-dir")
        store = FixtureStore(fixture_dir)
        robots_text = store.robots_text()
        xml_text = store.sitemap_text()
        if xml_text:
            sitemap_set = set(sitemap_urls(xml_text))
        lighthouse_fixture = store.lighthouse_json()

    issues: list[dict[str, Any]] = []
    pages: list[dict[str, Any]] = []
    structured: list[dict[str, Any]] = []
    link_inventory: list[dict[str, Any]] = []
    hashes: dict[str, list[str]] = defaultdict(list)
    titles: dict[str, list[str]] = defaultdict(list)
    status_by_url = {item["url"]: item.get("http_status") for item in fetch_record["fetches"]}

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
    if mode == "fixture" and not sitemap_set:
        add_issue("html.sitemap.missing", target or (urls[0] if urls else ""), "warning", "sitemap fixture missing")

    for fetch in fetch_record["fetches"]:
        url = fetch["url"]
        html = html_by_url.get(url)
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
            "in_sitemap": (url in sitemap_set) if sitemap_set else None,
        }
        if fetch.get("error") == "robots_disallow":
            add_issue("html.robots.disallow", url, "info", "URL skipped because robots.txt disallows it")
            pages.append(page_row)
            continue
        if fetch.get("http_status") and int(fetch["http_status"]) >= 400:
            add_issue("html.status.error", url, "error", f"HTTP status {fetch['http_status']}")
        if fetch.get("redirect_chain"):
            add_issue("html.redirect.chain", url, "info", "Redirect chain recorded")
        if not html:
            add_issue("html.fetch.failed", url, "error", fetch.get("error") or "HTML missing")
            pages.append(page_row)
            continue
        parsed = parse_html(html, url)
        title = parsed.get("title")
        description = parsed.get("meta_description")
        canonical = parsed.get("canonical")
        robots_meta = parsed.get("robots_meta")
        h1 = [item["text"] for item in parsed.get("headings") or [] if item.get("level") == 1]
        digest = duplication_hash(parsed.get("visible_text") or html)
        hashes[digest].append(url)
        if title:
            titles[title].append(url)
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
        pages.append(page_row)
        if not title:
            add_issue("html.title.missing", url, "error", "Title element missing")
        if not description:
            add_issue("html.description.missing", url, "warning", "Meta description missing")
        if not h1:
            add_issue("html.h1.missing", url, "warning", "H1 missing")
        if len(h1) > 1:
            add_issue("html.h1.multiple", url, "warning", "Multiple H1 elements")
        if not canonical:
            add_issue("html.canonical.missing", url, "warning", "Canonical link missing")
        elif canonical.rstrip("/") != (fetch.get("final_url") or url).rstrip("/"):
            add_issue("html.canonical.mismatch", url, "warning", "Canonical does not match final URL")
        if robots_meta and "noindex" in robots_meta.lower():
            add_issue("html.robots.noindex", url, "warning", "robots meta contains noindex")
        if sitemap_set and url not in sitemap_set and fetch.get("error") != "robots_disallow":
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
    ]
    rendered_vs_raw = "fixture" if mode == "fixture" else "raw_only"
    exit_partial = False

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
    elif mode != "fixture" and lighthouse_available() and chrome_available() and urls:
        timeout = float((config.get("budgets") or {}).get("lighthouse_timeout_seconds") or 120)
        live = run_live_lighthouse(urls[0], out_dir / "lighthouse-mobile.json", timeout)
        if live:
            lab_metrics.append(live)
            tools.append(
                tool_identity("lighthouse", "lighthouse", version=live.get("lighthouse_version"), invoked_as="node_subprocess")
            )
        else:
            unavailable.append(
                {
                    "field": "lab_metrics",
                    "reason": "tool_not_run",
                    "detail": "Live Lighthouse failed or timed out",
                }
            )
            exit_partial = True
    else:
        unavailable.append(
            {
                "field": "lab_metrics",
                "reason": "tool_not_run",
                "detail": "Lighthouse binary or Chrome unavailable; live lab metrics were not collected",
            }
        )
        tools.append(tool_identity("lighthouse", "lighthouse", version=None, invoked_as="not_run"))
        limitations.append("Live Lighthouse was not run. Fixture JSON is required for lab metric rows.")
        if mode != "fixture":
            exit_partial = True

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
    artifact["_partial"] = exit_partial
    return artifact
