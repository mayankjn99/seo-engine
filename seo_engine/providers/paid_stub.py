"""Paid rank/backlink stubs. They refuse and return zero rows."""

from __future__ import annotations

from typing import Any

from seo_engine.providers.base import provider_result


def collect_paid_rank(*, approve_paid: bool) -> dict[str, Any]:
    return _refuse("paid_rank", "paid_rank", approve_paid)


def collect_paid_backlinks(*, approve_paid: bool) -> dict[str, Any]:
    return _refuse("paid_backlinks", "paid_backlinks", approve_paid)


def _refuse(provider_id: str, provider_class: str, approve_paid: bool) -> dict[str, Any]:
    reason = "paid_disabled" if not approve_paid else "deferred"
    return provider_result(
        provider_id=provider_id,
        provider_class=provider_class,
        status="refused",
        execution_mode="not_run",
        rows=[],
        unavailable=[{"field": provider_id, "reason": "paid_provider_absent"}],
        refusal_reason=reason,
        error="Paid adapter is not implemented. No ranks, volumes, or backlinks were invented.",
    )
