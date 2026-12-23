"""Playwright render adapter. Fixture mode does not launch a browser."""

from __future__ import annotations

import importlib.util
from typing import Any

from seo_engine.errors import PolicyRefusal
from seo_engine.policy import assert_safe_fetch_url
from seo_engine.providers.base import provider_result


def playwright_installed() -> bool:
    return importlib.util.find_spec("playwright") is not None


def playwright_browser_present() -> bool:
    """Detect a local browser without launching or downloading one."""
    if not playwright_installed():
        return False
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return False
    try:
        manager = sync_playwright().start()
    except Exception:  # noqa: BLE001 - missing driver or browsers stay unavailable
        return False
    try:
        executable = manager.chromium.executable_path
        from pathlib import Path

        return bool(executable) and Path(executable).is_file()
    except Exception:  # noqa: BLE001
        return False
    finally:
        try:
            manager.stop()
        except Exception:  # noqa: BLE001
            pass


def render_provider_status() -> dict[str, Any]:
    installed = playwright_installed()
    browser = playwright_browser_present() if installed else False
    if not installed:
        return {
            "status": "unavailable",
            "reason": "tool_not_run",
            "detail": "Playwright is not installed",
            "playwright_installed": False,
            "browser_present": False,
            "working": False,
        }
    if not browser:
        return {
            "status": "unavailable",
            "reason": "tool_not_run",
            "detail": "Playwright is installed but no local browser is present. Browser download is not approved.",
            "playwright_installed": True,
            "browser_present": False,
            "working": False,
        }
    return {
        "status": "unavailable",
        "reason": "not_authorized",
        "detail": "Local Playwright browser is present, but live render is not authorized in this packet.",
        "playwright_installed": True,
        "browser_present": True,
        "working": False,
    }


def render_url(url: str, *, mode: str) -> dict[str, Any]:
    if mode != "fixture":
        try:
            assert_safe_fetch_url(url, resolve_dns=False)
        except PolicyRefusal as exc:
            return provider_result(
                provider_id="playwright",
                provider_class="fetch",
                status="refused",
                execution_mode="not_run",
                unavailable=[{"field": "js_rendered_html", "reason": "not_authorized"}],
                error=str(exc),
                refusal_reason="ssrf_blocked",
                tool={"name": "playwright", "version": None, "revision": None},
            )
    if mode == "fixture":
        return provider_result(
            provider_id="playwright",
            provider_class="fetch",
            status="unavailable",
            execution_mode="fixture",
            unavailable=[{"field": "js_rendered_html", "reason": "tool_not_run"}],
            error="Fixture mode does not launch a browser",
            tool={"name": "playwright", "version": None, "revision": None},
        )
    status = render_provider_status()
    return provider_result(
        provider_id="playwright",
        provider_class="fetch",
        status="unavailable",
        execution_mode="not_run",
        unavailable=[{"field": "js_rendered_html", "reason": status["reason"]}],
        error=status["detail"],
        tool={"name": "playwright", "version": None, "revision": None},
    )
