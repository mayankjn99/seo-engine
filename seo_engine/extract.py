"""Public content extraction."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from seo_engine.envelope import empty_coverage, make_envelope, tool_identity
from seo_engine.errors import ConfigError
from seo_engine.fetch import fetch_urls
from seo_engine.html_parse import parse_html
from seo_engine.io_util import write_json
from seo_engine.providers.fixture import FixtureStore
from seo_engine.schema_validate import validate_instance
from seo_engine.sitemap import parse_sitemap
from seo_engine.terms import extract_terms

try:
    import trafilatura
except ImportError:  # pragma: no cover
    trafilatura = None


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
    sitemap_topics: list[dict[str, Any]] = []
    if mode == "fixture" and fixture_dir is not None:
        store = FixtureStore(fixture_dir)
        xml_text = store.sitemap_text()
        if xml_text:
            sitemap_topics = parse_sitemap(xml_text, source_url=(store.origin or "") + "sitemap.xml")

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
    for fetch in fetch_record["fetches"]:
        url = fetch["url"]
        html = html_by_url.get(url)
        page = {
            "source_url": url,
            "retrieved_at": fetch["retrieved_at"],
            "fetch_status": "skipped_robots"
            if fetch.get("error") == "robots_disallow"
            else ("ok" if html else (fetch.get("error") or "failed")),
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
        if not html:
            pages.append(page)
            continue
        parsed = parse_html(html, url)
        main_text = _extract_main_text(html, url, parsed.get("visible_text") or "")
        extract_path = out_dir / "extracts" / f"{_safe_name(url)}.txt"
        extract_path.parent.mkdir(parents=True, exist_ok=True)
        extract_path.write_text(main_text, encoding="utf-8")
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
        page.update(
            {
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

    # Deduplicate tool identities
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
    if not keybert_used and mode != "fixture":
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
