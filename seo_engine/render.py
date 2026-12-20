"""Playwright render adapter. Fixture mode does not launch a browser."""

from __future__ import annotations

from typing import Any

from seo_engine.providers.base import provider_result


def render_url(url: str, *, mode: str) -> dict[str, Any]:
    if mode == "fixture":
        return provider_result(
            provider_id="playwright",
            provider_class="fetch",
            status="unavailable",
            execution_mode="fixture",
            unavailable=[{"field": "js_rendered_html", "reason": "tool_not_run"}],
            tool={"name": "playwright", "version": None, "revision": None},
        )
    try:
        import playwright  # noqa: F401
    except ImportError:
        return provider_result(
            provider_id="playwright",
            provider_class="fetch",
            status="unavailable",
            execution_mode="not_run",
            unavailable=[{"field": "js_rendered_html", "reason": "tool_not_run"}],
            error="Playwright is not installed",
            tool={"name": "playwright", "version": None, "revision": None},
        )
    return provider_result(
        provider_id="playwright",
        provider_class="fetch",
        status="unavailable",
        execution_mode="not_run",
        unavailable=[{"field": "js_rendered_html", "reason": "not_authorized"}],
        error="Live Playwright render is not authorized in this packet",
        tool={"name": "playwright", "version": None, "revision": None},
    )
