"""GEO fixture, manual, and authorized-provider gate."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from seo_engine.envelope import empty_coverage, make_envelope, tool_identity, unavailable
from seo_engine.errors import ConfigError, PolicyRefusal
from seo_engine.html_parse import parse_html
from seo_engine.io_util import read_json, write_json
from seo_engine.schema_validate import validate_instance
from seo_engine.telemetry import operation_span

NEGATION_TOKENS = {"not", "no", "never", "none", "without", "neither", "nor", "cannot", "can't"}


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
    with operation_span(
        operation="geo",
        task_id=f"{run_id}-geo",
        input_value={
            "geo_mode": geo_mode,
            "execution_mode": execution_mode,
            "has_estimates": bool(estimates_path),
            "has_audit": bool(audit),
        },
        provider_version="0.1.0",
    ) as span:
        artifact = _build_geo_log(
            geo_mode=geo_mode,
            prompts_path=prompts_path,
            observations_path=observations_path,
            estimates_path=estimates_path,
            audit=audit,
            facts_path=facts_path,
            out_dir=out_dir,
            run_id=run_id,
            execution_mode=execution_mode,
            approve_credentials=approve_credentials,
            extract=extract,
            html_dir=html_dir,
        )
        span["output_value"] = {
            "estimate_count": len(artifact.get("estimates") or []),
            "observation_count": len(artifact.get("observations") or []),
            "evidence_tag": artifact.get("evidence_tag"),
        }
        span["count"] = len(artifact.get("observations") or [])
        return artifact


def _build_geo_log(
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
    load_estimates = _should_load_estimates(
        execution_mode=execution_mode,
        geo_mode=geo_mode,
        estimates_path=estimates_path,
    )
    estimates_payload = (
        read_json(estimates_path) if load_estimates and estimates_path and estimates_path.is_file() else {"estimates": []}
    )
    facts = read_json(facts_path) if facts_path and facts_path.is_file() else None

    prompt_source = "fixture" if geo_mode == "fixture" and execution_mode == "fixture" else "operator"
    prompts = []
    for item in _input_rows(prompts_payload, "prompts", ("prompt_id", "text")):
        prompts.append(
            {
                "prompt_id": item["prompt_id"],
                "text": item["text"],
                "source": item.get("source") or prompt_source,
                **{k: item[k] for k in ("business", "region", "intent") if k in item},
            }
        )

    fixture_observations = geo_mode == "fixture" and execution_mode == "fixture"
    observations = []
    for item in _input_rows(observations_payload, "observations", ("observation_id", "prompt_id", "provider", "observed_at")):
        answer = item.get("answer")
        # All rows require visible answer evidence, including synthetic fixtures.
        brand = item.get("brand")
        mention = (
            bool(_phrase_present(brand, answer)) if answer and brand else None
        )
        urls = item.get("cited_urls") or []
        answer_urls = {match.rstrip(".,;!?)]") for match in re.findall(r"https?://[^\s<>\"']+", answer or "")}
        supported_urls = [url for url in urls if url in answer_urls]
        citation = (bool(supported_urls) if answer else None)
        observations.append(
            {
                "observation_id": item["observation_id"],
                "prompt_id": item["prompt_id"],
                "provider": item["provider"],
                "observed_at": item["observed_at"],
                "data_class": "geo_observation",
                "mention": mention,
                "citation": citation,
                "cited_urls": supported_urls,
                "answer": answer,
                "model": item.get("model"),
                "source": item.get("source"),
                "brand": brand,
                "factual_notes": item.get("factual_notes") or "",
                "fact_check": _fact_check(item, facts) if answer else "not_checked",
                "fact_check_source": item.get("fact_check_source"),
                "fact_ids": item.get("fact_ids") or [],
                "fixture": fixture_observations or bool(item.get("fixture") and execution_mode == "fixture"),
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
    evidence_tag = "fixture" if fixture_observations else "unavailable"
    artifact = make_envelope(
        artifact_type="geo_prompt_log",
        run_id=run_id,
        execution_mode=execution_mode,
        tools=[
            tool_identity(
                "seo_engine.geo",
                "geo",
                version="0.1.0",
                invoked_as="fixture" if geo_mode == "fixture" and execution_mode == "fixture" else "manual",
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
            "Manual answers and fact checks are operator-reported and require review; matching does not prove correctness.",
            "Brand mention is a literal text match and needs contextual review.",
            "llms.txt is not required.",
            "No citation counts were invented.",
            "facts_in_text uses word-boundary matching. Substring overlap cannot establish a fact.",
            "Negated or unclear fact matches fail or need review.",
        ],
        target=(audit or {}).get("target"),
        evidence_tag=evidence_tag,
    )
    artifact["geo_mode"] = geo_mode
    artifact["prompts"] = prompts
    artifact["observations"] = observations
    artifact["estimates"] = estimates
    artifact["own_site_checks"] = own_site_checks
    validate_instance(artifact, "geo-prompt-log.schema.json")
    write_json(out_dir / "geo-prompt-log.json", artifact)
    return artifact


def _input_rows(payload: Any, key: str, required: tuple[str, ...]) -> list[dict[str, Any]]:
    """Accept a wrapped or bare array; reject malformed imports explicitly."""
    rows = payload.get(key) if isinstance(payload, dict) else payload
    if not isinstance(rows, list):
        raise ConfigError(f"GEO {key} must be an array")
    for index, row in enumerate(rows):
        if not isinstance(row, dict) or any(
            not isinstance(row.get(field), str) or not row[field] for field in required
        ):
            raise ConfigError(f"GEO {key}[{index}] requires nonempty string fields: {', '.join(required)}")
    return rows


def _should_load_estimates(*, execution_mode: str, geo_mode: str, estimates_path: Path | None) -> bool:
    if estimates_path is None:
        return False
    if execution_mode == "fixture" or geo_mode == "fixture" and execution_mode == "fixture":
        return True
    if execution_mode != "fixture":
        # Live estimates stay empty unless the operator supplied a file.
        return True
    return geo_mode == "fixture"


def _fact_check(item: dict[str, Any], facts: dict[str, Any] | None) -> str:
    if not facts:
        return "no_fact_file"
    fact_ids = {str(f.get("id")) for f in facts.get("facts", []) if f.get("id")}
    refs = item.get("fact_ids") or []
    # An operator conclusion is retained only with identifiable fact and reviewer provenance.
    if (item.get("fact_check_source") and refs and set(refs) <= fact_ids
            and item.get("fact_check") in {"matches_fact_file", "contradicts_fact_file"}):
        return item["fact_check"]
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
            "url": (robots_issues[0].get("url") or url) if robots_issues else url,
            "kind": "crawlability",
            "result": "fail" if robots_issues else "unavailable",
            "detail": (
                "Audit reported a noindex finding; this is an indexability warning, not a complete crawlability assessment."
                if robots_issues else
                "No comprehensive crawlability assessment is available; absence of noindex findings is not sufficient."
            ),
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
    matched: list[str] = []
    missing: list[str] = []
    review: list[str] = []
    negated: list[str] = []
    for needle in needles:
        verdict = classify_fact_match(needle, page_text)
        if verdict == "pass":
            matched.append(needle)
        elif verdict == "fail":
            if _looks_negated(needle, page_text):
                negated.append(needle)
            else:
                missing.append(needle)
        else:
            review.append(needle)
    if negated:
        return "fail", "Negated or contradicted fact text: " + ", ".join(negated)
    if missing:
        return "fail", "Fact text missing from own-site page text: " + ", ".join(missing)
    if review:
        return "needs_review", "Fact match is unclear and needs review: " + ", ".join(review)
    return "needs_review", "Literal fact text matched; contextual verification required: " + ", ".join(matched)


def classify_fact_match(needle: str, page_text: str) -> str:
    needle_norm = " ".join((needle or "").split()).strip()
    haystack = " ".join((page_text or "").split())
    if not needle_norm or not haystack:
        return "fail"
    phrase_present = _phrase_present(needle_norm, haystack)
    if phrase_present and _needle_is_negative(needle_norm):
        return "needs_review"
    if _looks_negated(needle_norm, haystack):
        return "fail"
    if phrase_present:
        return "needs_review"
    needle_tokens = _tokens(needle_norm)
    hay_tokens = set(_tokens(haystack))
    if needle_tokens and all(token in hay_tokens for token in needle_tokens) and len(needle_tokens) >= 2:
        return "needs_review"
    if needle_norm.lower() in haystack.lower() and not _phrase_present(needle_norm, haystack):
        return "fail"
    return "fail"


def _phrase_present(needle: str, haystack: str) -> bool:
    pattern = r"(?<!\w)" + re.escape(needle.lower()) + r"(?!\w)"
    return re.search(pattern, haystack.lower()) is not None


def _needle_is_negative(needle: str) -> bool:
    return any(token in NEGATION_TOKENS for token in _tokens(needle))


def _looks_negated(needle: str, haystack: str) -> bool:
    tokens = _tokens(haystack)
    needle_tokens = _tokens(needle)
    if not needle_tokens:
        return False
    if _needle_is_negative(needle) and _phrase_present(needle, haystack):
        return False
    window = max(4, len(needle_tokens) + 2)
    lowered_needle = needle.lower()
    hay_lower = haystack.lower()
    if _needle_is_negative(needle):
        affirmative = " ".join(token for token in needle_tokens if token not in NEGATION_TOKENS)
        if affirmative and _phrase_present(affirmative, haystack) and not _phrase_present(needle, haystack):
            return True
        return False
    for index in range(len(tokens)):
        slice_tokens = tokens[index : index + len(needle_tokens)]
        if slice_tokens != needle_tokens:
            continue
        left = tokens[max(0, index - window) : index]
        right = tokens[index + len(needle_tokens) : index + len(needle_tokens) + window]
        if any(token in NEGATION_TOKENS for token in left + right):
            return True
    # "Home delivery is offered" vs "Home delivery is not offered"
    content = [token for token in needle_tokens if token not in {"is", "are", "was", "were", "be", "been"}]
    if len(content) >= 2:
        first, last = content[0], content[-1]
        pattern = (
            r"(?<!\w)"
            + re.escape(first)
            + r"(?:\W+\w+){0,6}?\W+(?:not|never|no)\W+(?:\w+\W+){0,4}?"
            + re.escape(last)
            + r"(?!\w)"
        )
        if re.search(pattern, hay_lower):
            return True
        if lowered_needle.endswith(" offered") and re.search(r"\bnot offered\b", hay_lower):
            if first in hay_lower:
                return True
    return False


def _tokens(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", (text or "").lower())


def _fact_needles(facts: dict[str, Any]) -> list[str]:
    needles: list[str] = []
    for item in facts.get("facts") or []:
        if not isinstance(item, dict):
            continue
        needle = str(item.get("text") or item.get("claim") or "").strip()
        if needle:
            needles.append(needle)
    return needles


def _safe_name(url: str) -> str:
    return "".join(ch if ch.isalnum() else "-" for ch in url)[:120]


def _page_url_for_html(path: Path, audit: dict[str, Any] | None, extract: dict[str, Any] | None) -> str:
    candidates: list[str] = []
    if audit:
        if audit.get("target"):
            candidates.append(str(audit["target"]))
        for page in audit.get("pages") or []:
            if page.get("url"):
                candidates.append(str(page["url"]))
    if extract:
        if extract.get("target"):
            candidates.append(str(extract["target"]))
        for page in extract.get("pages") or []:
            if page.get("source_url"):
                candidates.append(str(page["source_url"]))
        for url in extract.get("urls") or []:
            candidates.append(str(url))
    stem = path.stem
    for url in candidates:
        if _safe_name(url) == stem:
            return url
    if candidates:
        return candidates[0]
    return path.name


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
            base_url = _page_url_for_html(path, audit, extract)
            parsed = parse_html(html, base_url)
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
