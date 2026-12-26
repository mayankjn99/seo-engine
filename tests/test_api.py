from __future__ import annotations

import os
import socket
import subprocess
import sys
import threading
import time
import unittest
from unittest.mock import patch

import httpx
from fastapi.testclient import TestClient

from seo_engine.server import create_app, run_fixture_audit

TOKEN = "test-token-r2"
AUTH = {"Authorization": f"Bearer {TOKEN}"}


class ApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = TestClient(create_app(TOKEN))

    def test_healthz_unauthenticated(self) -> None:
        response = self.client.get("/healthz")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_missing_secret_fails_closed(self) -> None:
        with patch.dict(os.environ, {}, clear=False):
            os.environ.pop("SEO_ENGINE_API_TOKEN", None)
            with self.assertRaises(RuntimeError):
                create_app()

    def test_capabilities_requires_auth(self) -> None:
        self.assertEqual(self.client.get("/v1/capabilities").status_code, 401)
        self.assertEqual(
            self.client.get("/v1/capabilities", headers={"Authorization": "Bearer wrong"}).status_code,
            401,
        )
        ok = self.client.get("/v1/capabilities", headers=AUTH)
        self.assertEqual(ok.status_code, 200)
        body = ok.json()
        self.assertEqual(body["operations"], ["fixture-audit", "analyze", "jev-free-audit", "seo-remediation", "content-packet", "verify-seo-fixes", "check-content-claims"])
        self.assertTrue(body["live_fetch"])
        self.assertFalse(body["synthetic"])

    def test_fixture_audit_success(self) -> None:
        response = self.client.post("/v1/fixture-audit", headers=AUTH, json={"mode": "fixture"})
        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertTrue(body["synthetic"])
        self.assertEqual(body["mode"], "fixture")
        self.assertIn("audit", body)
        self.assertEqual(body["audit"].get("execution_mode"), "fixture")

    def test_malformed_and_unknown_fields(self) -> None:
        bad = self.client.post(
            "/v1/fixture-audit",
            headers={**AUTH, "Content-Type": "application/json"},
            content=b"{",
        )
        self.assertEqual(bad.status_code, 400)
        extra = self.client.post(
            "/v1/fixture-audit",
            headers=AUTH,
            json={"mode": "fixture", "url": "https://example.test/"},
        )
        self.assertEqual(extra.status_code, 400)
        self.assertEqual(extra.json()["error"], "unknown_fields")
        mode = self.client.post("/v1/fixture-audit", headers=AUTH, json={"mode": "live_public"})
        self.assertEqual(mode.status_code, 400)

    def test_unknown_path(self) -> None:
        self.assertEqual(self.client.get("/v1/analyze", headers=AUTH).status_code, 405)
        self.assertEqual(self.client.get("/docs").status_code, 404)

    def test_oversized_and_chunked_body(self) -> None:
        huge = b'{"mode":"fixture","pad":"' + (b"a" * (256 * 1024)) + b'"}'
        oversized = self.client.post(
            "/v1/fixture-audit",
            headers={**AUTH, "Content-Type": "application/json"},
            content=huge,
        )
        self.assertEqual(oversized.status_code, 413)

        def chunks():
            yield b'{"mode":"fixture","pad":"'
            yield b"b" * (256 * 1024)
            yield b'"}'

        chunked = self.client.post(
            "/v1/fixture-audit",
            headers={**AUTH, "Content-Type": "application/json"},
            content=chunks(),
        )
        self.assertEqual(chunked.status_code, 413)

    def test_busy_slot_and_health_while_busy(self) -> None:
        started = threading.Event()
        release = threading.Event()

        def slow_audit() -> dict:
            started.set()
            release.wait(timeout=5)
            return run_fixture_audit()

        with patch("seo_engine.server.run_fixture_audit", side_effect=slow_audit):
            result: dict[str, int] = {}

            def first() -> None:
                response = self.client.post("/v1/fixture-audit", headers=AUTH, json={})
                result["first"] = response.status_code

            worker = threading.Thread(target=first)
            worker.start()
            self.assertTrue(started.wait(timeout=5))
            health = self.client.get("/healthz")
            busy = self.client.post("/v1/fixture-audit", headers=AUTH, json={})
            release.set()
            worker.join(timeout=10)
        self.assertEqual(health.status_code, 200)
        self.assertEqual(busy.status_code, 429)
        self.assertEqual(result.get("first"), 200)

    def test_engine_failure_returns_stable_error(self) -> None:
        with patch("seo_engine.server.run_fixture_audit", side_effect=RuntimeError("boom")):
            response = self.client.post("/v1/fixture-audit", headers=AUTH, json={})
        self.assertEqual(response.status_code, 500)
        self.assertEqual(response.json()["error"], "engine_error")
        self.assertNotIn("boom", response.text)


class LiveServerConcurrencyTests(unittest.TestCase):
    def test_health_and_busy_reject_under_uvicorn(self) -> None:
        sock = socket.socket()
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
        sock.close()
        env = os.environ.copy()
        env["SEO_ENGINE_API_TOKEN"] = TOKEN
        env["PORT"] = str(port)
        env["SEO_ENGINE_AUDIT_DELAY_MS"] = "800"
        proc = subprocess.Popen(
            [sys.executable, "-m", "seo_engine.server"],
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        try:
            deadline = time.time() + 10
            while time.time() < deadline:
                try:
                    health = httpx.get(f"http://127.0.0.1:{port}/healthz", timeout=0.5)
                    if health.status_code == 200:
                        break
                except httpx.HTTPError:
                    time.sleep(0.1)
            else:
                self.fail("server did not become healthy")

            results: dict[str, httpx.Response] = {}

            def first() -> None:
                results["first"] = httpx.post(
                    f"http://127.0.0.1:{port}/v1/fixture-audit",
                    headers=AUTH,
                    json={"mode": "fixture"},
                    timeout=10,
                )

            worker = threading.Thread(target=first)
            worker.start()
            time.sleep(0.02)
            started = time.perf_counter()
            health = httpx.get(f"http://127.0.0.1:{port}/healthz", timeout=2)
            health_elapsed = time.perf_counter() - started
            second = httpx.post(
                f"http://127.0.0.1:{port}/v1/fixture-audit",
                headers=AUTH,
                json={"mode": "fixture"},
                timeout=10,
            )
            worker.join(timeout=10)
            self.assertEqual(health.status_code, 200)
            self.assertLess(health_elapsed, 0.5)
            self.assertEqual(results["first"].status_code, 200)
            self.assertEqual(second.status_code, 429)
        finally:
            proc.terminate()
            proc.wait(timeout=5)


if __name__ == "__main__":
    unittest.main()
