"""Lighthouse adapter. Fixture JSON is normalized. Live run requires a local binary."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path
from typing import Any

from seo_engine.envelope import utc_now
from seo_engine.errors import PolicyRefusal
from seo_engine.policy import assert_safe_fetch_url


def lighthouse_available() -> bool:
    return shutil.which("lighthouse") is not None


def chrome_available() -> bool:
    candidates = [
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chrome"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    ]
    return any(path and Path(path).exists() for path in candidates)


def lighthouse_provider_status() -> dict[str, Any]:
    binary = lighthouse_available()
    chrome = chrome_available()
    if binary and chrome:
        return {
            "status": "available",
            "reason": None,
            "detail": "Local Lighthouse executable and Chrome are present",
            "binary": shutil.which("lighthouse"),
        }
    missing = []
    if not binary:
        missing.append("lighthouse executable")
    if not chrome:
        missing.append("Chrome")
    return {
        "status": "unavailable",
        "reason": "tool_not_run",
        "detail": "Lighthouse provider unavailable: " + ", ".join(missing) + " missing",
        "binary": None,
    }


def load_fixture_metrics(fixture_json: dict[str, Any], json_pointer: str | None = None) -> dict[str, Any]:
    return normalize_lighthouse(fixture_json, json_pointer=json_pointer)


def normalize_lighthouse(payload: dict[str, Any], json_pointer: str | None = None) -> dict[str, Any]:
    audits = payload.get("audits") or {}
    categories = payload.get("categories") or {}
    form_factor = ((payload.get("configSettings") or {}).get("formFactor")) or "mobile"
    if form_factor not in {"mobile", "desktop"}:
        form_factor = "mobile"
    lcp = _numeric(audits, ["largest-contentful-paint"])
    inp = _numeric(audits, ["interaction-to-next-paint", "experimental-interaction-to-next-paint"])
    cls = _numeric(audits, ["cumulative-layout-shift"])
    a11y = _score(categories, "accessibility")
    seo = _score(categories, "seo")
    return {
        "url": payload.get("finalUrl") or payload.get("requestedUrl") or "",
        "data_class": "lab_metric",
        "form_factor": form_factor,
        "lighthouse_version": str(payload.get("lighthouseVersion") or "unknown"),
        "collected_at": _normalize_time(payload.get("fetchTime")),
        "lcp_ms": lcp,
        "inp_ms": inp,
        "cls": cls,
        "accessibility_score": a11y,
        "seo_score": seo,
        "json_pointer": json_pointer,
    }


def run_live_lighthouse(url: str, out_json: Path, timeout_seconds: float) -> dict[str, Any] | None:
    try:
        assert_safe_fetch_url(url, resolve_dns=True)
    except PolicyRefusal:
        return None
    binary = shutil.which("lighthouse")
    if not binary or not chrome_available():
        return None
    out_json.parent.mkdir(parents=True, exist_ok=True)
    command = [
        binary,
        url,
        "--quiet",
        "--chrome-flags=--headless --no-sandbox",
        "--output=json",
        f"--output-path={out_json}",
        "--form-factor=mobile",
        "--only-categories=performance,accessibility,seo",
    ]
    try:
        subprocess.run(
            command,
            check=True,
            timeout=timeout_seconds,
            capture_output=True,
            text=True,
        )
    except (subprocess.SubprocessError, OSError):
        return None
    if not out_json.is_file():
        return None
    payload = json.loads(out_json.read_text(encoding="utf-8"))
    return normalize_lighthouse(payload, json_pointer=str(out_json))


def _numeric(audits: dict[str, Any], keys: list[str]) -> float | None:
    for key in keys:
        item = audits.get(key) or {}
        value = item.get("numericValue")
        if isinstance(value, (int, float)):
            return float(value)
    return None


def _score(categories: dict[str, Any], name: str) -> float | None:
    item = categories.get(name) or {}
    value = item.get("score")
    if isinstance(value, (int, float)):
        return float(value)
    return None


def _normalize_time(value: Any) -> str:
    if isinstance(value, str) and value:
        if value.endswith("Z") or "+" in value[10:]:
            return value.replace(".000Z", "Z") if value.endswith(".000Z") else value
        return value
    return utc_now()
