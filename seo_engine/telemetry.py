"""Shared execution telemetry. Rows never contain secrets or raw HTML."""

from __future__ import annotations

import hashlib
import json
import os
import platform
import resource
import sys
import time
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator

from seo_engine import ENGINE_VERSION
from seo_engine.io_util import write_jsonl_atomic
from seo_engine.schema_validate import validate_instance

SCHEMA_NAME = "telemetry.schema.json"
FORBIDDEN_SUBSTRINGS = (
    "authorization",
    "api_key",
    "apikey",
    "password",
    "secret",
    "token",
    "bearer ",
    "<html",
    "<!doctype",
)
FIXTURE_HOST_MARKERS = (
    "own.example.test",
    "competitor.example.test",
    "bench.example.test",
    ".example.test",
)

_SESSION: "TelemetrySession | None" = None


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def safe_hash(value: Any) -> str | None:
    if value is None:
        return None
    payload = json.dumps(_sanitize(value), sort_keys=True, default=str, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def memory_sample() -> dict[str, Any]:
    usage = resource.getrusage(resource.RUSAGE_SELF)
    rss = int(usage.ru_maxrss)
    system = platform.system().lower()
    # Linux reports kilobytes; Darwin reports bytes.
    if system == "linux":
        rss *= 1024
    return {
        "rss_bytes": rss,
        "scope": "process_maxrss",
        "platform": system or sys.platform,
    }


def approval_category(*, mode: str, approve_live_fetch: bool = False, approve_credentials: bool = False, approve_paid: bool = False) -> str:
    if approve_paid:
        return "paid_api"
    if approve_credentials or mode == "live_credentialed":
        return "credentialed_access"
    if approve_live_fetch or mode in {"live_public", "live_credentialed"}:
        return "live_public_fetch"
    if mode == "fixture":
        return "fixture_none"
    return "none"


class TelemetrySession:
    def __init__(
        self,
        *,
        out_dir: Path,
        run_id: str,
        mode: str,
        approval: str,
    ) -> None:
        self.out_dir = out_dir
        self.run_id = run_id
        self.mode = mode
        self.approval = approval
        self.rows: list[dict[str, Any]] = []
        self.path = out_dir / "telemetry.jsonl"

    def emit(self, row: dict[str, Any]) -> dict[str, Any]:
        cleaned = _sanitize_row(row)
        validate_instance(cleaned, SCHEMA_NAME)
        self.rows.append(cleaned)
        write_jsonl_atomic(self.path, self.rows)
        return cleaned

    @contextmanager
    def span(
        self,
        *,
        operation: str,
        task_id: str | None = None,
        input_value: Any = None,
        provider_version: str | None = None,
        attempt: int = 1,
        cache_hit: bool | None = None,
        count: int | None = None,
        bytes_count: int | None = None,
        tokens: int | None = None,
        cost: float | None = None,
        extra: dict[str, Any] | None = None,
    ) -> Iterator[dict[str, Any]]:
        started_at = utc_now()
        started_mono = time.monotonic()
        state: dict[str, Any] = {
            "status": "ok",
            "error": None,
            "output_value": None,
            "count": count,
            "bytes": bytes_count,
            "cache_hit": cache_hit,
            "attempt": attempt,
            "tokens": tokens,
            "cost": cost,
        }
        try:
            yield state
        except Exception as exc:
            state["status"] = "error"
            state["error"] = _safe_error(exc)
            self._emit_from_state(
                operation=operation,
                task_id=task_id,
                started_at=started_at,
                started_mono=started_mono,
                input_value=input_value,
                provider_version=provider_version,
                extra=extra,
                state=state,
            )
            raise
        self._emit_from_state(
            operation=operation,
            task_id=task_id,
            started_at=started_at,
            started_mono=started_mono,
            input_value=input_value,
            provider_version=provider_version,
            extra=extra,
            state=state,
        )

    def _emit_from_state(
        self,
        *,
        operation: str,
        task_id: str | None,
        started_at: str,
        started_mono: float,
        input_value: Any,
        provider_version: str | None,
        extra: dict[str, Any] | None,
        state: dict[str, Any],
    ) -> None:
        duration_ms = round((time.monotonic() - started_mono) * 1000, 3)
        row = {
            "schema_version": 1,
            "artifact_type": "telemetry_event",
            "run_id": self.run_id,
            "task_id": task_id or operation,
            "operation": operation,
            "started_at": started_at,
            "ended_at": utc_now(),
            "duration_ms": duration_ms,
            "status": state.get("status") or "ok",
            "error": state.get("error"),
            "attempt": int(state.get("attempt") or 1),
            "cache_hit": state.get("cache_hit"),
            "input_hash": safe_hash(input_value),
            "output_hash": safe_hash(state.get("output_value")),
            "provider_version": provider_version or ENGINE_VERSION,
            "mode": self.mode,
            "count": state.get("count"),
            "bytes": state.get("bytes"),
            "tokens": state.get("tokens"),
            "cost": state.get("cost"),
            "memory": memory_sample(),
            "approval_category": self.approval,
        }
        if extra:
            row["extensions"] = _sanitize(extra)
        self.emit(row)


def current_session() -> TelemetrySession | None:
    return _SESSION


def start_session(
    *,
    out_dir: Path,
    run_id: str,
    mode: str,
    approval: str,
) -> TelemetrySession:
    global _SESSION
    out_dir.mkdir(parents=True, exist_ok=True)
    _SESSION = TelemetrySession(out_dir=out_dir, run_id=run_id, mode=mode, approval=approval)
    return _SESSION


def stop_session() -> None:
    global _SESSION
    _SESSION = None


@contextmanager
def session_scope(
    *,
    out_dir: Path,
    run_id: str,
    mode: str,
    approval: str,
) -> Iterator[TelemetrySession]:
    session = start_session(out_dir=out_dir, run_id=run_id, mode=mode, approval=approval)
    try:
        yield session
    finally:
        stop_session()


@contextmanager
def operation_span(**kwargs: Any) -> Iterator[dict[str, Any]]:
    session = current_session()
    if session is None:
        dummy: dict[str, Any] = {"status": "ok", "error": None, "output_value": None}
        try:
            yield dummy
        except Exception:
            dummy["status"] = "error"
            raise
        return
    with session.span(**kwargs) as state:
        yield state


def new_task_id(prefix: str) -> str:
    return f"{prefix}-{uuid.uuid4().hex[:12]}"


def _safe_error(exc: BaseException) -> str:
    message = f"{type(exc).__name__}: {exc}"
    lowered = message.lower()
    if any(token in lowered for token in FORBIDDEN_SUBSTRINGS) or any(marker in lowered for marker in FIXTURE_HOST_MARKERS):
        return f"{type(exc).__name__}: redacted"
    return message[:500]


def _sanitize(value: Any) -> Any:
    if isinstance(value, dict):
        cleaned = {}
        for key, item in value.items():
            key_l = str(key).lower()
            if key_l in {"html", "body", "raw_html", "secret", "password", "token", "authorization", "api_key", "api-key"}:
                continue
            if any(token in key_l for token in ("secret", "password", "authorization", "api_key")):
                continue
            cleaned[str(key)] = _sanitize(item)
        return cleaned
    if isinstance(value, (list, tuple)):
        return [_sanitize(item) for item in value[:50]]
    if isinstance(value, str):
        lowered = value.lower()
        if (
            any(token in lowered for token in FORBIDDEN_SUBSTRINGS)
            or any(marker in lowered for marker in FIXTURE_HOST_MARKERS)
            or len(value) > 4000
        ):
            return f"sha256:{hashlib.sha256(value.encode('utf-8')).hexdigest()}"
        return value
    if isinstance(value, (int, float, bool)) or value is None:
        return value
    return str(value)[:200]


def _sanitize_row(row: dict[str, Any]) -> dict[str, Any]:
    cleaned = _sanitize(row)
    blob = json.dumps(cleaned).lower()
    if any(token in blob for token in ("<html", "<!doctype", "authorization:", "bearer ")):
        raise ValueError("Telemetry row contained forbidden content")
    if any(marker in blob for marker in FIXTURE_HOST_MARKERS) and cleaned.get("mode") != "fixture":
        raise ValueError("Telemetry row contained a fixture host in live mode")
    return cleaned
