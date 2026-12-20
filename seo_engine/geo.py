"""GEO fixture, manual, and authorized-provider gate."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from seo_engine.envelope import empty_coverage, make_envelope, tool_identity, unavailable
from seo_engine.errors import ConfigError, PolicyRefusal
from seo_engine.html_parse import parse_html
from seo_engine.io_util import read_json, write_json
from seo_engine.schema_validate import validate_instance


def build_geo_log(
    *,
    geo_mode: str,
    prompts_path: Path | None,
    observations_path: Path | None,
    estimates_path: Path | None,
    audit: dict[str, Any] | None,
    facts_path: Path | None,
    out_dir: Path,
    run_id: str,
    execution_mode: str,
    approve_credentials: bool = False,
    extract: dict[str, Any] | None = None,
    html_dir: Path | None = None,
) -> dict[str, Any]:
    if geo_mode == "authorized_provider":
        raise PolicyRefusal(
            "GEO authorized_provider mode is refused until a real adapter and approval exist"
        )
    if geo_mode not in {"fixture", "manual"}:
        raise ConfigError(f"Unsupported geo mode: {geo_mode}")
    if prompts_path is None or not prompts_path.is_file():
        raise ConfigError("GEO prompts file is missing")
    if observations_path is None or not observations_path.is_file():
        raise ConfigError("GEO observations file is missing")

    prompts_payload = read_json(prompts_path)
    observations_payload = read_json(observations_path)
    estimates_payload = read_json(estimates_path) if estimates_path and estimates_path.is_file() else {"estimates": []}
    facts = read_json(facts_path) if facts_path and facts_path.is_file() else None

    prompt_source = "fixture" if geo_mode == "fixture" else "operator"
    prompts = []
    for item in prompts_payload.get("prompts") or prompts_payload:
        if isinstance(item, str):
            continue
        prompts.append(
            {
                "prompt_id": item["prompt_id"],
                "text": item["text"],
                "source": item.get("source") or prompt_source,
            }
        )

    observations = []
    for item in observations_payload.get("observations") or observations_payload:
        observations.append(
            {
                "observation_id": item["observation_id"],
                "prompt_id": item["prompt_id"],
                "provider": item["provider"],
                "observed_at": item["observed_at"],
                "data_class": "geo_observation",
                "mention": item.get("mention"),
                "citation": item.get("citation"),
                "cited_urls": item.get("cited_urls") or [],
                "factual_notes": item.get("factual_notes") or "",
                "fact_check": _fact_check(item, facts),
                "fixture": geo_mode == "fixture" or bool(item.get("fixture")),
            }
        )

    estimates = []
    for item in estimates_payload.get("estimates") or []:
        estimates.append(
            {
                "estimate_id": item["estimate_id"],
                "data_class": "geo_estimate",
                "label": item["label"],
                "value": item.get("value"),
                "method": item.get("method") or "operator_recorded_estimate",
            }
        )

    own_site_checks = _own_site_checks(audit, facts, extract=extract, html_dir=html_dir)
    artifact = make_envelope(
        artifact_type="geo_prompt_log",
        run_id=run_id,
        execution_mode=execution_mode,
        tools=[
            tool_identity(
                "seo_engine.geo",
                "geo",
                version="0.1.0",
                invoked_as="fixture" if geo_mode == "fixture" else "manual",
            )
        ],
        coverage=empty_coverage(["GEO collector unused. Observations come from fixture or manual files."]),
        unavailable_fields=[
            unavailable("geo_collector", "deferred", "Automated multi-provider collector is not implemented"),
            unavailable("citation_census", "not_applicable", "A one-day prompt check is not a GEO result"),
        ],
        limitations=[
            "Observations and estimates stay in separate arrays.",
            "Fixture rows are not live provider checks.",
            "llms.txt is not required.",
            "No citation counts were invented.",
            "facts_in_text is a substring match against own-site page text, not fact-file presence.",
        ],
        target=(audit or {}).get("target"),
        evidence_tag="fixture" if geo_mode == "fixture" else "verified_source_observation",
    )
    artifact["geo_mode"] = geo_mode
    artifact["prompts"] = prompts
    artifact["observations"] = observations
    artifact["estimates"] = estimates
    artifact["own_site_checks"] = own_site_checks
    validate_instance(artifact, "geo-prompt-log.schema.json")
    write_json(out_dir / "geo-prompt-log.json", artifact)
    return artifact


def _fact_check(item: dict[str, Any], facts: dict[str, Any] | None) -> str:
    if item.get("fact_check"):
        return item["fact_check"]
    if not facts:
        return "no_fact_file"
    return "not_checked"


def _own_site_checks(
    audit: dict[str, Any] | None,
    facts: dict[str, Any] | None,
    *,
    extract: dict[str, Any] | None = None,
    html_dir: Path | None = None,
) -> list[dict[str, Any]]:
    if not audit:
        return [
            {
                "check_id": "geo-own-unavailable",
                "url": "",
                "kind": "crawlability",
                "result": "unavailable",
                "detail": "Audit report was not supplied",
            }
        ]
    checks = []
    pages = audit.get("pages") or []
    url = pages[0]["url"] if pages else (audit.get("target") or "")
    robots_issues = [issue for issue in audit.get("issues") or [] if issue.get("issue_id") == "html.robots.noindex"]
    checks.append(
        {
            "check_id": "geo-crawlability",
            "url": url,
            "kind": "crawlability",
            "result": "fail" if robots_issues else "pass",
            "detail": "Reused audit robots/indexability findings",
        }
    )
    structured = audit.get("structured_data") or []
    checks.append(
        {
            "check_id": "geo-structured",
            "url": url,
            "kind": "structured_data_extracted",
            "result": "pass" if structured else "unavailable",
            "detail": "Structured-data extraction only; not validation",
        }
    )
    fact_result, detail = _facts_in_text_result(facts, audit, extract, html_dir)
    checks.append(
        {
            "check_id": "geo-facts",
            "url": url,
            "kind": "facts_in_text",
            "result": fact_result,
            "detail": detail,
        }
    )
    return checks


def _facts_in_text_result(
    facts: dict[str, Any] | None,
    audit: dict[str, Any] | None,
    extract: dict[str, Any] | None,
    html_dir: Path | None,
) -> tuple[str, str]:
    if not facts:
        return "unavailable", "No fact file supplied"
    needles = _fact_needles(facts)
    if not needles:
        return "unavailable", "Fact file contained no matchable text"
    page_text = _collect_own_site_text(audit, extract, html_dir)
    if not page_text.strip():
        return "unavailable", "No own-site page text available for facts-in-text match"
    haystack = page_text.lower()
    missing = [needle for needle in needles if needle.lower() not in haystack]
    matched = [needle for needle in needles if needle.lower() in haystack]
    if missing:
        return "fail", "Fact text missing from own-site page text: " + ", ".join(missing)
    return "pass", "Fact text matched in own-site page text: " + ", ".join(matched)


def _fact_needles(facts: dict[str, Any]) -> list[str]:
    needles: list[str] = []
    for item in facts.get("facts") or []:
        if not isinstance(item, dict):
            continue
        needle = str(item.get("text") or item.get("claim") or "").strip()
        if needle:
            needles.append(needle)
    return needles


def _collect_own_site_text(
    audit: dict[str, Any] | None,
    extract: dict[str, Any] | None,
    html_dir: Path | None,
) -> str:
    chunks: list[str] = []
    if extract:
        for page in extract.get("pages") or []:
            if page.get("fetch_status") == "skipped_robots":
                continue
            text = page.get("main_text") or ""
            if text:
                chunks.append(str(text))
            pointer = page.get("extract_pointer")
            if pointer and not text:
                path = Path(str(pointer))
                if path.is_file():
                    chunks.append(path.read_text(encoding="utf-8"))
            for key in ("title", "meta_description"):
                if page.get(key):
                    chunks.append(str(page[key]))
    if html_dir and html_dir.is_dir():
        for path in sorted(html_dir.glob("*.html")):
            html = path.read_text(encoding="utf-8")
            parsed = parse_html(html, "https://own.example.test/")
            if parsed.get("visible_text"):
                chunks.append(str(parsed["visible_text"]))
            if parsed.get("title"):
                chunks.append(str(parsed["title"]))
            if parsed.get("meta_description"):
                chunks.append(str(parsed["meta_description"]))
    if audit:
        for page in audit.get("pages") or []:
            for key in ("title", "meta_description"):
                if page.get(key):
                    chunks.append(str(page[key]))
            for heading in page.get("h1") or []:
                chunks.append(str(heading))
    return "\n".join(chunks)
