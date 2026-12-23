"""Shared provenance envelope."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from seo_engine import ENGINE_VERSION
from seo_engine.errors import ConfigError

SOFTWARE_LICENSE = "MIT; third-party adapters listed in NOTICE"


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def default_cost(*, model_download: bool = False, notes: list[str] | None = None) -> dict[str, Any]:
    return {
        "software_license": SOFTWARE_LICENSE,
        "paid_api_calls": 0,
        "credentialed_calls": 0,
        "model_download": model_download,
        "notes": notes or ["Default MVP path uses no paid or credentialed APIs."],
    }


def empty_coverage(notes: list[str] | None = None) -> dict[str, Any]:
    return {
        "urls_requested": 0,
        "urls_fetched": 0,
        "urls_skipped_robots": 0,
        "urls_failed": 0,
        "notes": notes or [],
    }


def unavailable(field: str, reason: str, detail: str | None = None) -> dict[str, Any]:
    return {"field": field, "reason": reason, "detail": detail}


def audit_unavailable_defaults() -> list[dict[str, Any]]:
    return [
        unavailable("field_cwv", "paid_provider_absent", "Lab Lighthouse only; field CWV unused"),
        unavailable("schema_validation", "deferred", "Extraction is not schema.org or rich-result validation"),
        unavailable("url_inspection", "credential_absent", "GSC URL Inspection unused"),
        unavailable("index_census", "not_applicable", "site: is not an index census"),
    ]


def make_envelope(
    *,
    artifact_type: str,
    run_id: str,
    execution_mode: str,
    tools: list[dict[str, Any]],
    coverage: dict[str, Any],
    unavailable_fields: list[dict[str, Any]],
    limitations: list[str],
    target: str | None = None,
    urls: list[str] | None = None,
    evidence_tag: str = "fixture",
    cost: dict[str, Any] | None = None,
    collected_at: str | None = None,
) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "schema_version": 1,
        "artifact_type": artifact_type,
        "run_id": run_id,
        "collected_at": collected_at or utc_now(),
        "execution_mode": execution_mode,
        "engine_version": ENGINE_VERSION,
        "target": target,
        "tools": tools,
        "coverage": coverage,
        "unavailable": unavailable_fields,
        "limitations": limitations,
        "cost": cost or default_cost(),
        "evidence_tag": evidence_tag,
    }
    if urls is not None:
        payload["urls"] = urls
    return payload


def tool_identity(
    name: str,
    role: str,
    *,
    version: str | None = None,
    revision: str | None = None,
    invoked_as: str = "python_library",
) -> dict[str, Any]:
    return {
        "name": name,
        "role": role,
        "version": version,
        "revision": revision,
        "invoked_as": invoked_as,
    }


def inherit_provenance(
    artifacts: list[dict[str, Any] | None],
    *,
    requested_mode: str,
    live_evidence_tag: str,
) -> tuple[str, str]:
    modes: list[str] = []
    tags: list[str] = []
    for artifact in artifacts:
        if not artifact:
            continue
        mode = artifact.get("execution_mode")
        tag = artifact.get("evidence_tag")
        if isinstance(mode, str) and mode:
            modes.append(mode)
        if isinstance(tag, str) and tag:
            tags.append(tag)
    fixture_modes = [mode for mode in modes if mode == "fixture"]
    live_modes = [mode for mode in modes if mode != "fixture"]
    fixture_tags = [tag for tag in tags if tag == "fixture"]
    live_tags = [tag for tag in tags if tag != "fixture"]
    if fixture_modes and live_modes:
        raise ConfigError("Mixed fixture and live inputs are refused")
    if fixture_tags and live_tags:
        raise ConfigError("Mixed fixture and live evidence tags are refused")
    if live_modes or live_tags:
        if requested_mode == "fixture" and (live_modes or live_tags):
            # Never label live inputs as fixture. Inherit live provenance.
            mode = live_modes[0] if live_modes else "live_public"
            return mode, live_evidence_tag
        if requested_mode != "fixture" and (fixture_modes or fixture_tags):
            raise ConfigError("Live mode cannot consume fixture-tagged artifacts")
        mode = live_modes[0] if live_modes else requested_mode
        if mode == "fixture":
            mode = "live_public"
        return mode, live_evidence_tag
    if requested_mode != "fixture" and (fixture_modes or fixture_tags or not modes):
        if fixture_modes or fixture_tags:
            raise ConfigError("Live mode cannot consume fixture-tagged artifacts")
    if fixture_modes or fixture_tags or requested_mode == "fixture":
        return "fixture", "fixture"
    return requested_mode, live_evidence_tag
