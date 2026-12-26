"""Evidence-backed remediation tasks remain separate from other operations."""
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


class RemediationTests(unittest.TestCase):
    def test_endpoint_returns_fix_tasks_without_fake_code_paths(self):
        client = TestClient(create_app("local-test-token"))
        def transport(url, *_):
            if url.endswith("/robots.txt"):
                return Response(404, {"content-type": "text/plain"}, "")
            return Response(200, {"content-type": "text/html"},
                            '<html lang="en"><head><title>Home</title></head><body><h1>Home</h1></body></html>')
        with patch("seo_engine.hosted_fetch._request", side_effect=transport), \
             patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0), \
             patch("seo_engine.server.run_analysis") as other_analysis:
            response = client.post("/v1/seo-remediation", headers=AUTH,
                                   json={"url": "https://example.com/", "max_pages": 1})
        self.assertEqual(response.status_code, 200, response.text)
        report = response.json()["report"]
        self.assertEqual(report["operation"], "seo_remediation")
        self.assertEqual(report["fix_status"], "not_applied")
        self.assertEqual(report["audit_coverage"]["extracted"], 1)
        canonical = next(t for t in report["tasks"] if t["rule_id"] == "canonical_missing")
        self.assertEqual(canonical["source_paths"], [])
        self.assertEqual(canonical["status"], "needs_local_code_review")
        self.assertEqual(canonical["evidence"][0]["url"], "https://example.com/")
        self.assertTrue(canonical["validation"])
        other_analysis.assert_not_called()

    def test_auth_and_untrusted_fields(self):
        client = TestClient(create_app("local-test-token"))
        self.assertEqual(client.post("/v1/seo-remediation", json={"url": "https://example.com/"}).status_code, 401)
        with patch("seo_engine.hosted_fetch._request") as transport:
            response = client.post("/v1/seo-remediation", headers=AUTH,
                                   json={"url": "https://example.com/", "source_path": "/secret"})
            self.assertEqual(response.status_code, 400)
            transport.assert_not_called()

    def test_remote_cli_uses_only_remediation_operation(self):
        result = {"mode": "live_public_keyless", "synthetic": False,
                  "report": {"operation": "seo_remediation", "status": "complete", "tasks": []}}
        response = MagicMock()
        response.status = 200
        response.read.return_value = json.dumps(result).encode()
        stdout = io.StringIO()
        with patch.dict(os.environ, {"SEO_ENGINE_API_TOKEN": "private-test-token",
                                  "SEO_ENGINE_BASE_URL": "https://api.example.com"}), \
             patch("seo_engine.remote.urllib.request.build_opener") as opener, \
             contextlib.redirect_stdout(stdout):
            opener.return_value.open.return_value.__enter__.return_value = response
            self.assertEqual(cli.main(["remediation", "https://example.com/", "--approve-live-fetch"]), 0)
            request = opener.return_value.open.call_args.args[0]
        self.assertEqual(request.full_url, "https://api.example.com/v1/seo-remediation")
        self.assertEqual(json.loads(request.data), {"url": "https://example.com/", "max_pages": 3})
        self.assertEqual(json.loads(stdout.getvalue()), result)
        self.assertNotIn("private-test-token", stdout.getvalue())


if __name__ == "__main__":
    unittest.main()
