"""Authenticated, bounded fixture and live public analysis API."""

from __future__ import annotations

import asyncio
import hmac
import json
import logging
import os
import tempfile
import threading
import time
import uuid
from pathlib import Path
from typing import Any

from seo_engine import ENGINE_VERSION
from seo_engine.audit_html import audit_site
from seo_engine.config import load_config
from seo_engine.io_util import read_url_list
from seo_engine.hosted_analysis import run_analysis, validate_input
from seo_engine.jev_audit import run_jev_audit, validate_input as validate_jev_input
from seo_engine.remediation import run_fix_plan
from seo_engine.content_packet import run_content_packet, validate_input as validate_content_input
from seo_engine.fix_verification import run_fix_verification, validate_input as validate_fix_verification_input
from seo_engine.claim_check import run_claim_check, validate_input as validate_claim_check_input
from seo_engine.dashboard import (ReviewStore, SigninAttempts, AIUnavailable, connection_status,
                                  start_opencode_signin, opencode_signin_status, run_preview, validate_run,
                                  DashboardInputError)
from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse, RedirectResponse

from seo_engine.paths import DEFAULT_FIXTURE_DIR

MAX_REQUEST_BYTES = 256 * 1024
MAX_RESPONSE_BYTES = 1024 * 1024
AUDIT_DEADLINE_SECONDS = 30
DASHBOARD_DEADLINE_SECONDS = 80
TOKEN_ENV = "SEO_ENGINE_API_TOKEN"
LOGGER = logging.getLogger("seo_engine.server")

LIMITATIONS = [
    "Synthetic fixture audit only.",
    "Live fetch, arbitrary URLs, and client-supplied paths are disabled.",
    "Fixture success does not prove live extraction quality.",
]


class BodyLimitError(Exception):
    """Raised when a request body exceeds the configured bound."""


def _token_from_env() -> str:
    token = os.environ.get(TOKEN_ENV, "")
    if not token:
        raise RuntimeError(f"{TOKEN_ENV} is required")
    return token


def _compare_token(provided: str, expected: str) -> bool:
    if not provided or not expected:
        return False
    return hmac.compare_digest(provided.encode("utf-8"), expected.encode("utf-8"))


async def _read_limited_body(request: Any) -> bytes:
    received = 0
    chunks: list[bytes] = []
    async for chunk in request.stream():
        received += len(chunk)
        if received > MAX_REQUEST_BYTES:
            raise BodyLimitError("request body exceeds 256 KiB")
        chunks.append(chunk)
    return b"".join(chunks)


def run_fixture_audit() -> dict[str, Any]:
    fixture_root = DEFAULT_FIXTURE_DIR
    pack = fixture_root / "own-site" if (fixture_root / "own-site").is_dir() else fixture_root
    urls = read_url_list(pack / "urls.txt")
    config = load_config()
    with tempfile.TemporaryDirectory(prefix="seo-engine-api-") as tmp:
        report = audit_site(
            urls,
            mode="fixture",
            out_dir=Path(tmp),
            run_id="api-fixture-audit",
            config=config,
            fixture_dir=pack,
            approve_live_fetch=False,
            no_cache=True,
            target=(config.get("site") or {}).get("origin"),
        )
    report.pop("_partial", None)
    delay_ms = int(os.environ.get("SEO_ENGINE_AUDIT_DELAY_MS", "0") or 0)
    if delay_ms > 0:
        time.sleep(min(delay_ms, 5000) / 1000)
    return report


def create_app(token: str | None = None) -> Any:
    expected = token if token is not None else _token_from_env()
    if not expected:
        raise RuntimeError(f"{TOKEN_ENV} is required")

    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    slot = threading.Lock()
    reviews = ReviewStore()
    signin_attempts = SigninAttempts()
    ui_root = Path(__file__).parent / "ui"

    def authenticate(request: Request) -> JSONResponse | None:
        header = request.headers.get("authorization", "")
        scheme, _, value = header.partition(" ")
        if scheme.lower() != "bearer" or not _compare_token(value, expected):
            return JSONResponse(
                status_code=401,
                content={"error": "unauthorized", "message": "Bearer token required"},
            )
        return None

    @app.middleware("http")
    async def correlate(request: Request, call_next: Any) -> Any:
        request_id = request.headers.get("x-request-id") or str(uuid.uuid4())
        request.state.request_id = request_id
        response = await call_next(request)
        response.headers["x-request-id"] = request_id
        LOGGER.info(
            "request_id=%s method=%s path=%s status=%s",
            request_id,
            request.method,
            request.url.path,
            response.status_code,
        )
        return response

    @app.get("/healthz")
    async def healthz() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/")
    async def home() -> Any:
        return RedirectResponse("/app", status_code=303)

    @app.get("/app")
    async def dashboard_page() -> Any:
        return FileResponse(ui_root / "index.html", media_type="text/html", headers={
            "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff",
            "Referrer-Policy": "no-referrer", "X-Frame-Options": "DENY",
            "Content-Security-Policy": "default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'self'; img-src 'self' data:; base-uri 'none'; form-action 'self'; frame-ancestors 'none'",
        })

    @app.get("/app/{asset}")
    async def dashboard_asset(asset: str) -> Any:
        if asset not in {"app.js", "style.css"}:
            return JSONResponse(status_code=404, content={"error": "not_found"})
        return FileResponse(ui_root / asset, media_type="text/javascript" if asset.endswith(".js") else "text/css",
                            headers={"Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"})

    @app.get("/v1/ui/config")
    async def dashboard_config(request: Request) -> Any:
        denied = authenticate(request)
        if denied:
            return denied
        return {"opencode_configured": bool(os.environ.get("OPENCODE_BASE_URL") and os.environ.get("OPENCODE_PASSWORD")),
                "byok_configured": True,
                "page_limit": 1, "keyword_mode": "offline_page_headings", "action_limit": 3, "ai_calls_per_run": 1,
                "jev_calls_per_run": 1,
                "review_storage": "preview_memory_only", "request_id": request.state.request_id}

    @app.get("/v1/ui/connection")
    async def dashboard_connection(request: Request) -> Any:
        denied = authenticate(request)
        if denied:
            return denied
        status = await asyncio.to_thread(connection_status)
        return {**status, "request_id": request.state.request_id}

    @app.post("/v1/ui/opencode/signin")
    async def dashboard_opencode_signin(request: Request) -> Any:
        denied = authenticate(request)
        if denied:
            return denied
        try:
            attempt = await asyncio.to_thread(start_opencode_signin)
            signin_attempts.set(attempt["attempt_id"])
            return JSONResponse(content={**attempt, "request_id": request.state.request_id},
                                headers={"Cache-Control": "no-store"})
        except AIUnavailable as exc:
            return JSONResponse(status_code=503, content={"error": "ai_unavailable", "message": str(exc),
                                                          "request_id": request.state.request_id})

    @app.get("/v1/ui/opencode/signin/{attempt_id}")
    async def dashboard_opencode_signin_status(request: Request, attempt_id: str) -> Any:
        denied = authenticate(request)
        if denied:
            return denied
        if not signin_attempts.allowed(attempt_id):
            return JSONResponse(status_code=404, content={"error": "attempt_unavailable",
                                                          "request_id": request.state.request_id})
        try:
            status = await asyncio.to_thread(opencode_signin_status, attempt_id)
            return JSONResponse(content={**status, "request_id": request.state.request_id},
                                headers={"Cache-Control": "no-store"})
        except (AIUnavailable, DashboardInputError) as exc:
            return JSONResponse(status_code=503, content={"error": "ai_unavailable", "message": str(exc),
                                                          "request_id": request.state.request_id})

    @app.post("/v1/ui/run")
    async def dashboard_run(request: Request) -> Any:
        denied = authenticate(request)
        if denied:
            return denied
        request_id = request.state.request_id
        try:
            raw = await asyncio.wait_for(_read_limited_body(request), timeout=5)
        except BodyLimitError:
            return JSONResponse(status_code=413, content={"error": "payload_too_large", "request_id": request_id})
        except TimeoutError:
            return JSONResponse(status_code=408, content={"error": "request_timeout", "request_id": request_id})
        if len(raw) > 16 * 1024:
            return JSONResponse(status_code=413, content={"error": "payload_too_large", "request_id": request_id})
        try:
            inputs = validate_run(json.loads(raw.decode("utf-8")))
        except (UnicodeDecodeError, json.JSONDecodeError, DashboardInputError, RecursionError) as exc:
            message = str(exc) if isinstance(exc, DashboardInputError) else "Invalid JSON input"
            return JSONResponse(status_code=400, content={"error": "invalid_input", "message": message, "request_id": request_id})
        if not slot.acquire(blocking=False):
            return JSONResponse(status_code=429, content={"error": "busy", "request_id": request_id})
        work = asyncio.create_task(asyncio.to_thread(run_preview, inputs))
        def completed(task):
            try:
                task.exception()
            except asyncio.CancelledError:
                pass
            finally:
                slot.release()
        work.add_done_callback(completed)
        try:
            result = await asyncio.wait_for(asyncio.shield(work), timeout=DASHBOARD_DEADLINE_SECONDS)
            result["request_id"] = request_id
            if len(json.dumps(result).encode("utf-8")) > MAX_RESPONSE_BYTES:
                return JSONResponse(status_code=500, content={"error": "response_too_large", "request_id": request_id})
            reviews.add(result["run_id"])
            LOGGER.info("preview_run run_id=%s prompt_version=%s prompt_sha256=%s audit_status=%s audit_requests=%s keyword_status=%s keyword_pages=%s keyword_requests=%s keyword_candidates=%s jev_status=%s jev_requests=%s research_status=%s search_requests=%s results=%s ai_status=%s model=%s",
                        result["run_id"], result["evaluation"]["prompt_version"],
                        result["evaluation"]["prompt_sha256"], result["analysis"]["status"],
                        result["evaluation"]["audit_requests"],
                        result["keywords"]["status"], result["evaluation"]["keyword_pages"],
                        result["evaluation"]["keyword_requests"], result["evaluation"]["keyword_candidates"],
                        result["evaluation"]["jev_status"], result["evaluation"]["jev_requests"],
                        result["research"]["status"], result["evaluation"]["web_search_requests"],
                        result["evaluation"]["web_result_count"], result["ai"]["status"],
                        result["ai"].get("model"))
            return JSONResponse(content=result, headers={"Cache-Control": "no-store"})
        except TimeoutError:
            return JSONResponse(status_code=504, content={"error": "deadline_exceeded", "request_id": request_id})
        except Exception:
            LOGGER.error("dashboard_run_failed request_id=%s", request_id)
            return JSONResponse(status_code=500, content={"error": "engine_error", "request_id": request_id})

    @app.post("/v1/ui/review")
    async def dashboard_review(request: Request) -> Any:
        denied = authenticate(request)
        if denied:
            return denied
        try:
            raw = await _read_limited_body(request)
            if len(raw) > 2048:
                raise BodyLimitError
            review_payload = json.loads(raw.decode("utf-8"))
            result = reviews.review(review_payload)
        except BodyLimitError:
            return JSONResponse(status_code=413, content={"error": "payload_too_large", "request_id": request.state.request_id})
        except (UnicodeDecodeError, json.JSONDecodeError, DashboardInputError, RecursionError) as exc:
            message = str(exc) if isinstance(exc, DashboardInputError) else "Invalid JSON input"
            return JSONResponse(status_code=400, content={"error": "invalid_input", "message": message,
                                                         "request_id": request.state.request_id})
        LOGGER.info("preview_review run_id=%s verdict=%s feedback_length=%s",
                    review_payload["run_id"], result["status"], len(result["feedback"]))
        return JSONResponse(content={"review": result, "request_id": request.state.request_id},
                            headers={"Cache-Control": "no-store"})

    @app.get("/v1/capabilities")
    async def capabilities(request: Request) -> Any:
        denied = authenticate(request)
        if denied:
            return denied
        return {
            "version": ENGINE_VERSION,
            "mode": "live_public",
            "synthetic": False,
            "operations": ["fixture-audit", "analyze", "jev-free-audit", "seo-remediation", "content-packet", "verify-seo-fixes", "check-content-claims"],
            "live_fetch": True,
            "dashboard_path": "/app",
            "dashboard_ai_configured": bool(os.environ.get("OPENCODE_BASE_URL") and os.environ.get("OPENCODE_PASSWORD")),
            "dashboard_jev_mode": "one_time_typesafe_key",
            "operation_modes": {"fixture-audit": "fixture", "analyze": "live_public", "jev-free-audit": "live_public_keyless", "seo-remediation": "live_public_keyless", "content-packet": "live_public_content_evidence", "verify-seo-fixes": "live_public_keyless", "check-content-claims": "live_public_content_check"},
            "limitations": ["Bounded raw HTML sample of public IPv4 HTTP(S) sites.",
                            "Competitor URLs are supplied; no search provider, measured rankings, backlink index or live inference.",
                            "No codebase upload, client paths, arbitrary headers or credentials in analysis operations.",
                            "Jev free audit uses only bounded raw-HTML page rules; no Jev judgments, PageSpeed or full-site probes."] ,
            "request_id": request.state.request_id,
        }

    @app.post("/v1/fixture-audit")
    async def fixture_audit(request: Request) -> Any:
        denied = authenticate(request)
        if denied:
            return denied
        try:
            raw = await _read_limited_body(request)
        except BodyLimitError:
            return JSONResponse(
                status_code=413,
                content={"error": "payload_too_large", "request_id": request.state.request_id},
            )
        if raw:
            try:
                payload = json.loads(raw.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                return JSONResponse(
                    status_code=400,
                    content={"error": "malformed_json", "request_id": request.state.request_id},
                )
            if not isinstance(payload, dict):
                return JSONResponse(
                    status_code=400,
                    content={"error": "invalid_body", "request_id": request.state.request_id},
                )
            extra = set(payload) - {"mode"}
            if extra:
                return JSONResponse(
                    status_code=400,
                    content={
                        "error": "unknown_fields",
                        "fields": sorted(extra),
                        "request_id": request.state.request_id,
                    },
                )
            if payload.get("mode", "fixture") != "fixture":
                return JSONResponse(
                    status_code=400,
                    content={"error": "unsupported_mode", "request_id": request.state.request_id},
                )
        if not slot.acquire(blocking=False):
            return JSONResponse(
                status_code=429,
                content={"error": "busy", "request_id": request.state.request_id},
            )
        work = asyncio.create_task(asyncio.to_thread(run_fixture_audit))
        timed_out = False
        try:
            try:
                report = await asyncio.wait_for(asyncio.shield(work), timeout=AUDIT_DEADLINE_SECONDS)
            except TimeoutError:
                timed_out = True
                report = await work
            if timed_out:
                return JSONResponse(
                    status_code=504,
                    content={"error": "deadline_exceeded", "request_id": request.state.request_id},
                )
            body = {
                "version": ENGINE_VERSION,
                "mode": "fixture",
                "synthetic": True,
                "request_id": request.state.request_id,
                "limitations": LIMITATIONS,
                "audit": report,
            }
            encoded = json.dumps(body).encode("utf-8")
            if len(encoded) > MAX_RESPONSE_BYTES:
                return JSONResponse(
                    status_code=500,
                    content={"error": "response_too_large", "request_id": request.state.request_id},
                )
            return JSONResponse(content=body)
        except Exception:
            LOGGER.error("fixture_audit_failed request_id=%s", request.state.request_id)
            return JSONResponse(
                status_code=500,
                content={"error": "engine_error", "request_id": request.state.request_id},
            )
        finally:
            if not work.done():
                await work
            slot.release()

    @app.post("/v1/analyze")
    async def analyze(request: Request) -> Any:
        denied = authenticate(request)
        if denied:
            return denied
        request_id = request.state.request_id
        try:
            raw = await asyncio.wait_for(_read_limited_body(request), timeout=5)
        except BodyLimitError:
            return JSONResponse(status_code=413, content={"error": "payload_too_large", "request_id": request_id})
        except TimeoutError:
            return JSONResponse(status_code=408, content={"error": "request_timeout", "request_id": request_id})
        try:
            inputs = validate_input(json.loads(raw.decode("utf-8")))
        except (UnicodeDecodeError, json.JSONDecodeError, ValueError, RecursionError) as exc:
            message = str(exc) if isinstance(exc, ValueError) and not isinstance(exc, (UnicodeDecodeError, json.JSONDecodeError)) else "Invalid JSON input"
            return JSONResponse(status_code=400, content={"error": "invalid_input", "message": message, "request_id": request_id})
        if not slot.acquire(blocking=False):
            return JSONResponse(status_code=429, content={"error": "busy", "request_id": request_id})
        work = asyncio.create_task(asyncio.to_thread(run_analysis, inputs))
        # Keep the shared concurrency slot until the background thread completes,
        # even when a client disconnects or the HTTP deadline expires.
        def completed(task):
            try:
                task.exception()
            except asyncio.CancelledError:
                pass
            finally:
                slot.release()
        work.add_done_callback(completed)
        try:
            report = await asyncio.wait_for(asyncio.shield(work), timeout=AUDIT_DEADLINE_SECONDS)
            body = {"version": ENGINE_VERSION, "mode": "live_public", "synthetic": False,
                    "request_id": request_id, "report": report}
            if len(json.dumps(body).encode("utf-8")) > MAX_RESPONSE_BYTES:
                return JSONResponse(status_code=500, content={"error": "response_too_large", "request_id": request_id})
            return JSONResponse(content=body)
        except TimeoutError:
            return JSONResponse(status_code=504, content={"error": "deadline_exceeded", "request_id": request_id})
        except Exception:
            LOGGER.error("live_analysis_failed request_id=%s", request_id)
            return JSONResponse(status_code=500, content={"error": "engine_error", "request_id": request_id})

    @app.post("/v1/jev-free-audit")
    async def jev_free_audit(request: Request) -> Any:
        denied = authenticate(request)
        if denied:
            return denied
        request_id = request.state.request_id
        try:
            raw = await asyncio.wait_for(_read_limited_body(request), timeout=5)
        except BodyLimitError:
            return JSONResponse(status_code=413, content={"error": "payload_too_large", "request_id": request_id})
        except TimeoutError:
            return JSONResponse(status_code=408, content={"error": "request_timeout", "request_id": request_id})
        try:
            inputs = validate_jev_input(json.loads(raw.decode("utf-8")))
        except (UnicodeDecodeError, json.JSONDecodeError, ValueError, RecursionError) as exc:
            message = str(exc) if isinstance(exc, ValueError) and not isinstance(exc, (UnicodeDecodeError, json.JSONDecodeError)) else "Invalid JSON input"
            return JSONResponse(status_code=400, content={"error": "invalid_input", "message": message, "request_id": request_id})
        if not slot.acquire(blocking=False):
            return JSONResponse(status_code=429, content={"error": "busy", "request_id": request_id})
        work = asyncio.create_task(asyncio.to_thread(run_jev_audit, inputs))
        def completed(task):
            try:
                task.exception()
            except asyncio.CancelledError:
                pass
            finally:
                slot.release()
        work.add_done_callback(completed)
        try:
            report = await asyncio.wait_for(asyncio.shield(work), timeout=AUDIT_DEADLINE_SECONDS)
            body = {"version": ENGINE_VERSION, "mode": "live_public_keyless", "synthetic": False,
                    "request_id": request_id, "report": report}
            if len(json.dumps(body).encode("utf-8")) > MAX_RESPONSE_BYTES:
                return JSONResponse(status_code=500, content={"error": "response_too_large", "request_id": request_id})
            return JSONResponse(content=body)
        except TimeoutError:
            return JSONResponse(status_code=504, content={"error": "deadline_exceeded", "request_id": request_id})
        except Exception:
            LOGGER.exception("jev_free_audit_failed request_id=%s", request_id)
            return JSONResponse(status_code=500, content={"error": "engine_error", "request_id": request_id})

    @app.post("/v1/seo-remediation")
    async def seo_remediation(request: Request) -> Any:
        denied = authenticate(request)
        if denied:
            return denied
        request_id = request.state.request_id
        try:
            raw = await asyncio.wait_for(_read_limited_body(request), timeout=5)
        except BodyLimitError:
            return JSONResponse(status_code=413, content={"error": "payload_too_large", "request_id": request_id})
        except TimeoutError:
            return JSONResponse(status_code=408, content={"error": "request_timeout", "request_id": request_id})
        try:
            inputs = validate_jev_input(json.loads(raw.decode("utf-8")))
        except (UnicodeDecodeError, json.JSONDecodeError, ValueError, RecursionError) as exc:
            message = str(exc) if isinstance(exc, ValueError) and not isinstance(exc, (UnicodeDecodeError, json.JSONDecodeError)) else "Invalid JSON input"
            return JSONResponse(status_code=400, content={"error": "invalid_input", "message": message, "request_id": request_id})
        if not slot.acquire(blocking=False):
            return JSONResponse(status_code=429, content={"error": "busy", "request_id": request_id})
        work = asyncio.create_task(asyncio.to_thread(run_fix_plan, inputs))
        def completed(task):
            try:
                task.exception()
            except asyncio.CancelledError:
                pass
            finally:
                slot.release()
        work.add_done_callback(completed)
        try:
            report = await asyncio.wait_for(asyncio.shield(work), timeout=AUDIT_DEADLINE_SECONDS)
            body = {"version": ENGINE_VERSION, "mode": "live_public_keyless", "synthetic": False,
                    "request_id": request_id, "report": report}
            if len(json.dumps(body).encode("utf-8")) > MAX_RESPONSE_BYTES:
                return JSONResponse(status_code=500, content={"error": "response_too_large", "request_id": request_id})
            return JSONResponse(content=body)
        except TimeoutError:
            return JSONResponse(status_code=504, content={"error": "deadline_exceeded", "request_id": request_id})
        except Exception:
            LOGGER.exception("seo_remediation_failed request_id=%s", request_id)
            return JSONResponse(status_code=500, content={"error": "engine_error", "request_id": request_id})

    @app.post("/v1/content-packet")
    async def content_packet(request: Request) -> Any:
        denied = authenticate(request)
        if denied:
            return denied
        request_id = request.state.request_id
        try:
            raw = await asyncio.wait_for(_read_limited_body(request), timeout=5)
        except BodyLimitError:
            return JSONResponse(status_code=413, content={"error": "payload_too_large", "request_id": request_id})
        except TimeoutError:
            return JSONResponse(status_code=408, content={"error": "request_timeout", "request_id": request_id})
        try:
            inputs = validate_content_input(json.loads(raw.decode("utf-8")))
        except (UnicodeDecodeError, json.JSONDecodeError, ValueError, RecursionError) as exc:
            message = str(exc) if isinstance(exc, ValueError) and not isinstance(exc, (UnicodeDecodeError, json.JSONDecodeError)) else "Invalid JSON input"
            return JSONResponse(status_code=400, content={"error": "invalid_input", "message": message, "request_id": request_id})
        if not slot.acquire(blocking=False):
            return JSONResponse(status_code=429, content={"error": "busy", "request_id": request_id})
        work = asyncio.create_task(asyncio.to_thread(run_content_packet, inputs))
        def completed(task):
            try:
                task.exception()
            except asyncio.CancelledError:
                pass
            finally:
                slot.release()
        work.add_done_callback(completed)
        try:
            report = await asyncio.wait_for(asyncio.shield(work), timeout=AUDIT_DEADLINE_SECONDS)
            body = {"version": ENGINE_VERSION, "mode": "live_public_content_evidence", "synthetic": False,
                    "request_id": request_id, "report": report}
            if len(json.dumps(body).encode("utf-8")) > MAX_RESPONSE_BYTES:
                return JSONResponse(status_code=500, content={"error": "response_too_large", "request_id": request_id})
            return JSONResponse(content=body)
        except TimeoutError:
            return JSONResponse(status_code=504, content={"error": "deadline_exceeded", "request_id": request_id})
        except Exception:
            LOGGER.exception("content_packet_failed request_id=%s", request_id)
            return JSONResponse(status_code=500, content={"error": "engine_error", "request_id": request_id})

    async def execute_checked_operation(request: Request, validator: Any, handler: Any, mode: str) -> Any:
        denied = authenticate(request)
        if denied:
            return denied
        request_id = request.state.request_id
        try:
            raw = await asyncio.wait_for(_read_limited_body(request), timeout=5)
        except BodyLimitError:
            return JSONResponse(status_code=413, content={"error": "payload_too_large", "request_id": request_id})
        except TimeoutError:
            return JSONResponse(status_code=408, content={"error": "request_timeout", "request_id": request_id})
        try:
            inputs = validator(json.loads(raw.decode("utf-8")))
        except (UnicodeDecodeError, json.JSONDecodeError, ValueError, RecursionError) as exc:
            message = str(exc) if isinstance(exc, ValueError) and not isinstance(exc, (UnicodeDecodeError, json.JSONDecodeError)) else "Invalid JSON input"
            return JSONResponse(status_code=400, content={"error": "invalid_input", "message": message, "request_id": request_id})
        if not slot.acquire(blocking=False):
            return JSONResponse(status_code=429, content={"error": "busy", "request_id": request_id})
        work = asyncio.create_task(asyncio.to_thread(handler, inputs))
        def completed(task):
            try:
                task.exception()
            except asyncio.CancelledError:
                pass
            finally:
                slot.release()
        work.add_done_callback(completed)
        try:
            report = await asyncio.wait_for(asyncio.shield(work), timeout=AUDIT_DEADLINE_SECONDS)
            body = {"version": ENGINE_VERSION, "mode": mode, "synthetic": False,
                    "request_id": request_id, "report": report}
            if len(json.dumps(body).encode("utf-8")) > MAX_RESPONSE_BYTES:
                return JSONResponse(status_code=500, content={"error": "response_too_large", "request_id": request_id})
            return JSONResponse(content=body)
        except TimeoutError:
            return JSONResponse(status_code=504, content={"error": "deadline_exceeded", "request_id": request_id})
        except Exception:
            LOGGER.error("checked_operation_failed request_id=%s", request_id)
            return JSONResponse(status_code=500, content={"error": "engine_error", "request_id": request_id})

    @app.post("/v1/verify-seo-fixes")
    async def verify_seo_fixes(request: Request) -> Any:
        return await execute_checked_operation(request, validate_fix_verification_input,
                                               run_fix_verification, "live_public_keyless")

    @app.post("/v1/check-content-claims")
    async def check_content_claims(request: Request) -> Any:
        return await execute_checked_operation(request, validate_claim_check_input,
                                               run_claim_check, "live_public_content_check")

    return app


def main() -> None:
    import uvicorn

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    app = create_app()
    host = os.environ.get("SEO_ENGINE_HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", "8000"))
    uvicorn.run(app, host=host, port=port, workers=1, log_level="info")


if __name__ == "__main__":
    main()
