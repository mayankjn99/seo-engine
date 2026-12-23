"""Public content extraction."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from seo_engine.envelope import empty_coverage, make_envelope, tool_identity
from seo_engine.errors import ConfigError
from seo_engine.fetch import fetch_urls
from seo_engine.html_parse import parse_html
from seo_engine.io_util import write_json, write_text_atomic
from seo_engine.providers.fixture import FixtureStore
from seo_engine.schema_validate import validate_instance
from seo_engine.sitemap import load_live_sitemap, parse_sitemap
from seo_engine.telemetry import operation_span
from seo_engine.terms import extract_terms

try:
    import trafilatura
except ImportError:  # pragma: no cover
    trafilatura = None

BLOCKED_MARKERS = (
    "access denied",
    "request blocked",
    "captcha",
    "attention required",
    "enable javascript and cookies",
    "bot detection",
)


def extract_pages(
    urls: list[str],
    *,
    mode: str,
    out_dir: Path,
    run_id: str,
    config: dict[str, Any],
    fixture_dir: Path | None,
    competitor_set_source: str,
    approve_live_fetch: bool = False,
    no_cache: bool = False,
    artifact_name: str = "extraction-record.json",
    target: str | None = None,
) -> dict[str, Any]:
    with operation_span(
        operation="extract",
        task_id=f"{run_id}-extract",
        input_value={"urls": urls, "mode": mode, "target": target},
        provider_version="0.1.0",
        count=len(urls),
    ) as span:
        artifact = _extract_pages(
            urls,
            mode=mode,
            out_dir=out_dir,
            run_id=run_id,
            config=config,
            fixture_dir=fixture_dir,
            competitor_set_source=competitor_set_source,
            approve_live_fetch=approve_live_fetch,
            no_cache=no_cache,
            artifact_name=artifact_name,
            target=target,
        )
        span["output_value"] = {
            "page_count": len(artifact.get("pages") or []),
            "evidence_tag": artifact.get("evidence_tag"),
            "statuses": [page.get("fetch_status") for page in artifact.get("pages") or []],
        }
        span["count"] = len(artifact.get("pages") or [])
        return artifact


def _extract_pages(
    urls: list[str],
    *,
    mode: str,
    out_dir: Path,
    run_id: str,
    config: dict[str, Any],
    fixture_dir: Path | None,
    competitor_set_source: str,
    approve_live_fetch: bool = False,
    no_cache: bool = False,
    artifact_name: str = "extraction-record.json",
    target: str | None = None,
) -> dict[str, Any]:
    with operation_span(
        operation="fetch",
        task_id=f"{run_id}-fetch",
        input_value={"urls": urls, "mode": mode, "target": target, "caller": "extract"},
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
    sitemap_topics: list[dict[str, Any]] = []
    if mode == "fixture" and fixture_dir is not None:
        store = FixtureStore(fixture_dir)
        xml_text = store.sitemap_text()
        if xml_text:
            sitemap_topics = parse_sitemap(xml_text, source_url=(store.origin or "") + "sitemap.xml")
    elif mode != "fixture":
        origin = target or (urls[0] if urls else "")
        budgets = config.get("budgets") or {}
        live_map = load_live_sitemap(
            origin=origin,
            robots_text=None,
            user_agent=config.get("user_agent") or "seo-engine/0.1",
            timeout=float(budgets.get("timeout_seconds") or 20),
            execution_mode=mode,
            resolve_dns=True,
        )
        if live_map.get("known"):
            sitemap_topics = list(live_map.get("topics") or [])

    pages: list[dict[str, Any]] = []
    tools = [
        tool_identity(
            "trafilatura" if trafilatura is not None else "stdlib-html",
            "extract",
            version=getattr(trafilatura, "__version__", None) if trafilatura is not None else None,
            invoked_as="python_library" if trafilatura is not None else "python_library",
        )
    ]
    keybert_used = False
    lexical_used = False
    for fetch in fetch_record["fetches"]:
        url = fetch["url"]
        html = html_by_url.get(url)
        page = {
            "source_url": url,
            "retrieved_at": fetch["retrieved_at"],
            "fetch_status": _base_fetch_status(fetch, html),
            "robots_status": fetch["robots_status"],
            "title": None,
            "meta_description": None,
            "canonical": None,
            "headings": [],
            "main_text": "",
            "terms": [],
            "links": [],
            "sitemap_topics": [],
        }
        if fetch.get("error") == "robots_disallow":
            pages.append(page)
            continue
        if not html:
            pages.append(page)
            continue
        parsed, parse_error = _parse_html_safe(html, url)
        if parse_error:
            page["fetch_status"] = "malformed"
            pages.append(page)
            continue
        main_text = _extract_main_text(html, url, parsed.get("visible_text") or "")
        extract_path = out_dir / "extracts" / f"{_safe_name(url)}.txt"
        extract_path.parent.mkdir(parents=True, exist_ok=True)
        write_text_atomic(extract_path, main_text)
        terms, model_info = extract_terms(
            title=parsed.get("title"),
            headings=parsed.get("headings") or [],
            main_text=main_text,
            mode=mode,
            config=config,
        )
        if model_info.get("stub"):
            tools.append(
                tool_identity("fixture-stub", "terms", version="0.1.0", invoked_as="fixture")
            )
        elif model_info.get("lexical"):
            lexical_used = True
            tools.append(
                tool_identity("lexical-ngram", "terms", version="0.1.0", invoked_as="python_library")
            )
        elif model_info.get("keybert_ran"):
            keybert_used = True
            tools.append(
                tool_identity(
                    "keybert",
                    "terms",
                    version="0.9.0",
                    invoked_as="python_library",
                )
            )
        fetch_status = _classify_extract_status(
            fetch=fetch,
            html=html,
            parsed=parsed,
            main_text=main_text,
        )
        page.update(
            {
                "fetch_status": fetch_status,
                "title": parsed.get("title"),
                "meta_description": parsed.get("meta_description"),
                "canonical": parsed.get("canonical"),
                "headings": parsed.get("headings") or [],
                "main_text": main_text,
                "extract_pointer": str(extract_path),
                "terms": terms,
                "links": parsed.get("links") or [],
                "sitemap_topics": [
                    {
                        "topic": item["topic"],
                        "source_sitemap_url": item.get("source_sitemap_url"),
                        "data_class": "sitemap_topic",
                    }
                    for item in sitemap_topics
                ],
            }
        )
        pages.append(page)

    unique_tools = []
    seen = set()
    for tool in tools:
        key = (tool["name"], tool["role"])
        if key in seen:
            continue
        seen.add(key)
        unique_tools.append(tool)

    coverage = fetch_record["coverage"]
    limitations = [
        "Extracted terms are page terms. They are not rankings or search-demand data.",
        "KeyLLM is disabled.",
    ]
    if mode == "fixture":
        limitations.append("Fixture term extraction stubs embeddings and does not download a model.")
    if lexical_used and mode != "fixture":
        limitations.append("Live terms used deterministic lexical n-grams with provenance. KeyBERT did not run.")
    if not keybert_used and mode != "fixture" and not lexical_used:
        limitations.append("Live KeyBERT did not run; heading and title terms still emit.")

    artifact = make_envelope(
        artifact_type="extraction_record",
        run_id=run_id,
        execution_mode=mode if mode in {"fixture", "live_public", "live_credentialed"} else "fixture",
        tools=unique_tools,
        coverage=coverage if coverage else empty_coverage(),
        unavailable_fields=[],
        limitations=limitations,
        target=target,
        urls=urls,
        evidence_tag="fixture" if mode == "fixture" else "verified_source_observation",
    )
    artifact["competitor_set_source"] = competitor_set_source
    artifact["pages"] = pages
    validate_instance(artifact, "extraction-record.schema.json")
    write_json(out_dir / artifact_name, artifact)
    return artifact


def _base_fetch_status(fetch: dict[str, Any], html: str | None) -> str:
    if fetch.get("error") == "robots_disallow":
        return "skipped_robots"
    if html:
        return "ok"
    return fetch.get("error") or "failed"


def _parse_html_safe(html: str, url: str) -> tuple[dict[str, Any], str | None]:
    try:
        parsed = parse_html(html, url)
    except Exception as exc:  # noqa: BLE001 - malformed HTML must not crash extract
        return {}, str(exc)
    if not isinstance(parsed, dict):
        return {}, "parse_failed"
    return parsed, None


def _classify_extract_status(
    *,
    fetch: dict[str, Any],
    html: str,
    parsed: dict[str, Any],
    main_text: str,
) -> str:
    status = fetch.get("http_status")
    headings = parsed.get("headings") or []
    text = (main_text or "").strip()
    visible = str(parsed.get("visible_text") or "").strip()
    usable_headings = [item for item in headings if str(item.get("text") or "").strip()]
    lowered_html = html.lower()
    lowered_visible = visible.lower()
    lowered_text = text.lower()
    if any(
        marker in lowered_html or marker in lowered_visible or marker in lowered_text
        for marker in BLOCKED_MARKERS
    ):
        return "blocked"
    if _looks_malformed_html(html) and not text:
        return "malformed"
    if text or usable_headings:
        return "ok"
    if looks_like_js_shell(html, visible):
        return "render_required"
    if status == 200 or status is None:
        return "empty"
    return "empty"


def _looks_malformed_html(html: str) -> bool:
    lowered = (html or "").lower()
    if "<title>" in lowered and "</title>" not in lowered:
        return True
    if "<html" in lowered and "</html>" not in lowered:
        return True
    if lowered.count("<") != lowered.count(">"):
        return True
    return False


def looks_like_js_shell(html: str, visible_text: str) -> bool:
    lowered = html.lower()
    script_count = lowered.count("<script")
    if script_count and len((visible_text or "").strip()) < 40:
        return True
    if 'id="root"' in lowered or "id='root'" in lowered or 'id="app"' in lowered:
        return len((visible_text or "").strip()) < 40
    return False


def _extract_main_text(html: str, url: str, fallback: str) -> str:
    if trafilatura is not None:
        text = trafilatura.extract(
            html,
            url=url,
            include_comments=False,
            include_tables=True,
            favor_recall=True,
        )
        if text and text.strip():
            return text.strip()
    return fallback.strip()


def _safe_name(url: str) -> str:
    return "".join(ch if ch.isalnum() else "-" for ch in url)[:120]


def require_fixture_dir(path: Path | None) -> Path:
    if path is None:
        raise ConfigError("Fixture directory is required")
    return path
