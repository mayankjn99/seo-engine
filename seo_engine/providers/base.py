"""Provider result helper."""

from __future__ import annotations

from typing import Any

from seo_engine.envelope import utc_now


def provider_result(
    *,
    provider_id: str,
    provider_class: str,
    status: str,
    execution_mode: str,
    rows: list[Any] | None = None,
    unavailable: list[dict[str, Any]] | None = None,
    error: str | None = None,
    refusal_reason: str | None = None,
    tool: dict[str, Any] | None = None,
) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "provider_id": provider_id,
        "provider_class": provider_class,
        "status": status,
        "execution_mode": execution_mode,
        "collected_at": utc_now(),
        "rows": rows or [],
        "unavailable": unavailable or [],
        "error": error,
        "refusal_reason": refusal_reason,
        "cost": {"paid_api_calls": 0, "credentialed_calls": 0},
    }
    if tool:
        payload["tool"] = tool
    return payload
