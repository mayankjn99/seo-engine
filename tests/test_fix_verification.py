"""Fresh checks cannot be bypassed by caller-supplied claims of completion."""
import contextlib
import io
import json
import os
import unittest
from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient

from seo_engine import cli
from seo_engine.hosted_fetch import Response
from seo_engine.server import create_app


AUTH = {"Authorization": "Bearer local-test-token"}


class FixVerificationTests(unittest.TestCase):
    def test_fresh_findings_and_unassessed_scope(self):
        client = TestClient(create_app("local-test-token"))
        def transport(url, *_):
            if url.endswith("/robots.txt"):
                return Response(404, {"content-type": "text/plain"}, "")
            if url.endswith("/about"):
                return Response(200, {"content-type": "text/html"},
                                '<html><head><title>Repeated title</title></head><body><h2>About</h2></body></html>')
            return Response(200, {"content-type": "text/html"},
                            '<html><head><title>Repeated title</title></head><body><h1>Home</h1><a href="/about">About</a></body></html>')
        checks = [{"rule_id": "canonical_missing"}, {"rule_id": "title_duplicate"},
                  {"rule_id": "h1_missing", "page_url": "https://example.com/about"},
                  {"rule_id": "h1_missing", "page_url": "https://example.com/absent"}]
        with patch("seo_engine.hosted_fetch._request", side_effect=transport), \
             patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0), \
             patch("seo_engine.server.run_analysis") as other_analysis:
            response = client.post("/v1/verify-seo-fixes", headers=AUTH,
                                   json={"url": "https://example.com/", "max_pages": 2, "checks": checks})
        self.assertEqual(response.status_code, 200, response.text)
        report = response.json()["report"]
        self.assertEqual(report["status"], "partial")
        self.assertEqual([c["state"] for c in report["checks"]],
                         ["still_observed", "still_observed", "still_observed", "unassessed"])
        self.assertIsNone(report["checks"][-1]["observed_at"])
        other_analysis.assert_not_called()

    def test_caller_flags_and_unsafe_inputs_rejected(self):
        client = TestClient(create_app("local-test-token"))
        self.assertEqual(client.post("/v1/verify-seo-fixes", json={"url": "https://example.com/"}).status_code, 401)
        with patch("seo_engine.hosted_fetch._request") as transport:
            for body in ({"url": "https://example.com/", "checks": [{"rule_id": "canonical_missing", "fixed": True}]},
                         {"url": "https://example.com/", "checks": [{"rule_id": "canonical_missing", "page_url": "http://127.0.0.1/"}]},
                         {"url": "https://example.com/", "checks": [{"rule_id": "title_duplicate", "page_url": "https://other.example/"}]},
                         {"url": "https://example.com/", "checks": [{"rule_id": "sitemap_missing"}]}):
                with self.subTest(body=body):
                    self.assertEqual(client.post("/v1/verify-seo-fixes", headers=AUTH, json=body).status_code, 400)
            transport.assert_not_called()

    def test_remote_cli_calls_only_verification(self):
        result = {"mode": "live_public_keyless", "synthetic": False,
                  "report": {"operation": "verify_seo_fixes", "status": "complete", "checks": []}}
        response = MagicMock()
        response.status = 200
        response.read.return_value = json.dumps(result).encode()
        stdout = io.StringIO()
        with patch.dict(os.environ, {"SEO_ENGINE_API_TOKEN": "private-test-token",
                                  "SEO_ENGINE_BASE_URL": "https://api.example.com"}), \
             patch("seo_engine.remote.urllib.request.build_opener") as opener, \
             contextlib.redirect_stdout(stdout):
            opener.return_value.open.return_value.__enter__.return_value = response
            self.assertEqual(cli.main(["verify-fixes", "https://example.com/", "--rule", "canonical_missing",
                                       "--approve-live-fetch"]), 0)
            request = opener.return_value.open.call_args.args[0]
        self.assertEqual(request.full_url, "https://api.example.com/v1/verify-seo-fixes")
        self.assertEqual(json.loads(request.data)["checks"], [{"rule_id": "canonical_missing"}])
        self.assertNotIn("private-test-token", stdout.getvalue())


if __name__ == "__main__":
    unittest.main()
