"""Secret-free run config loader."""

from __future__ import annotations

from copy import deepcopy
from pathlib import Path
from typing import Any

from seo_engine.errors import ConfigError
from seo_engine.io_util import read_json
from seo_engine.paths import DEFAULT_CONFIG, REPO_ROOT, resolve_configured_path
from seo_engine.schema_validate import validate_instance

DEFAULTS: dict[str, Any] = {
    "schema_version": 1,
    "execution_mode": "fixture",
    "output_dir": "artifacts/runs",
    "cache_dir": ".cache/seo-engine",
    "render": "when_needed",
    "user_agent": "seo-engine/0.1 (+local research; robots respected)",
    "respect_robots": True,
    "allow_private_networks": False,
    "budgets": {
        "max_urls": 50,
        "timeout_seconds": 20,
        "min_delay_seconds": 1,
        "max_retries": 2,
        "lighthouse_timeout_seconds": 120,
    },
    "approvals": {
        "live_public_fetch": False,
        "credentialed_access": False,
        "paid_api": False,
    },
    "term_extraction": {
        "enabled": True,
        "model_id": "sentence-transformers/all-MiniLM-L6-v2",
        "model_revision": None,
        "keyllm_enabled": False,
        "fixture_stub_embeddings": True,
    },
}


def _merge(base: dict[str, Any], overlay: dict[str, Any]) -> dict[str, Any]:
    merged = deepcopy(base)
    for key, value in overlay.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def load_config(path: str | Path | None = None) -> dict[str, Any]:
    config_path = Path(path) if path else DEFAULT_CONFIG
    if not config_path.is_file():
        raise ConfigError(f"Config file not found: {config_path}")
    try:
        raw = read_json(config_path)
    except Exception as exc:  # noqa: BLE001 - surface parse errors as config errors
        raise ConfigError(f"Malformed config {config_path}: {exc}") from exc
    if not isinstance(raw, dict):
        raise ConfigError("Config must be a JSON object")
    if raw.get("respect_robots") is False:
        raise ConfigError("respect_robots must be true")
    if raw.get("allow_private_networks") is True:
        raise ConfigError("allow_private_networks must be false")
    term_cfg = raw.get("term_extraction") or {}
    if isinstance(term_cfg, dict) and term_cfg.get("keyllm_enabled") is True:
        raise ConfigError("keyllm_enabled must be false")
    merged = _merge(DEFAULTS, raw)
    try:
        validate_instance(merged, "run-config.schema.json")
    except Exception as exc:  # noqa: BLE001
        raise ConfigError(str(exc)) from exc
    merged["_config_path"] = str(config_path.resolve())
    merged["_repo_root"] = str(REPO_ROOT)
    return merged


def resolve_path(config: dict[str, Any], value: str | None) -> Path | None:
    if not value:
        return None
    path = Path(value)
    if path.is_absolute():
        return path
    return resolve_configured_path(value)
