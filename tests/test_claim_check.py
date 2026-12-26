"""A cited quote is checked against fresh source text, never promoted to truth."""
import contextlib
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient

from seo_engine import cli
from seo_engine.hosted_fetch import Response
from seo_engine.server import create_app


AUTH = {"Authorization": "Bearer local-test-token"}
URL = "https://example.com/"


class ClaimCheckTests(unittest.TestCase):
    def test_observed_quote_does_not_validate_business_truth(self):
        client = TestClient(create_app("local-test-token"))
        payload = {"url": URL, "draft": "We collect pre-loved clothes. We saved 100000 tonnes.",
                   "claims": [{"id": "claim-one", "text": "We collect pre-loved clothes",
                               "source_url": URL, "quote": "We collect pre-loved clothes"}]}
        def transport(url, *_):
            if url.endswith("/robots.txt"):
                return Response(404, {"content-type": "text/plain"}, "")
            return Response(200, {"content-type": "text/html"},
                            '<html><body><main><h1>About us</h1><p>We collect pre-loved clothes.</p></main></body></html>')
        with patch("seo_engine.hosted_fetch._request", side_effect=transport), \
             patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0), \
             patch("seo_engine.server.run_analysis") as other_analysis:
            response = client.post("/v1/check-content-claims", headers=AUTH, json=payload)
        self.assertEqual(response.status_code, 200, response.text)
        report = response.json()["report"]
        self.assertEqual(report["status"], "partial")
        self.assertEqual(report["claims"][0]["state"], "exact_claim_observed_review_required")
        self.assertEqual(report["claims"][0]["truth_status"], "unverified")
        self.assertEqual(report["unmapped_numeric_tokens"], ["100000"])
        self.assertTrue(report["review_required"])
        self.assertNotIn("draft", report)
        other_analysis.assert_not_called()

    def test_false_quote_and_untrusted_fields(self):
        client = TestClient(create_app("local-test-token"))
        payload = {"url": URL, "draft": "We serve 20 cities.",
                   "claims": [{"id": "claim-one", "text": "We serve 20 cities",
                               "source_url": URL, "quote": "We serve 20 cities"}]}
        with patch("seo_engine.hosted_fetch._request", side_effect=lambda u,*_: Response(404, {"content-type":"text/plain"}, "") if u.endswith("/robots.txt") else Response(200, {"content-type":"text/html"}, "<html><body><main>No such claim here.</main></body></html>")), \
             patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0):
            response = client.post("/v1/check-content-claims", headers=AUTH, json=payload)
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()["report"]["claims"][0]["state"], "quote_not_observed")
        self.assertEqual(client.post("/v1/check-content-claims", json=payload).status_code, 401)
        with patch("seo_engine.hosted_fetch._request") as transport:
            for bad in ({**payload, "approved": True},
                        {**payload, "claims": [{**payload["claims"][0], "eligible": True}]},
                        {**payload, "claims": [{**payload["claims"][0], "source_url": "http://127.0.0.1/"}]},
                        {**payload, "claims": [{**payload["claims"][0], "source_url": "https://other.example/"}]}):
                with self.subTest(bad=bad):
                    self.assertEqual(client.post("/v1/check-content-claims", headers=AUTH, json=bad).status_code, 400)
            transport.assert_not_called()

    def test_cli_requires_explicit_draft_upload(self):
        payload = {"url": URL, "draft": "We collect pre-loved clothes.",
                   "claims": [{"id": "claim-one", "text": "We collect pre-loved clothes",
                               "source_url": URL, "quote": "We collect pre-loved clothes"}]}
        result = {"mode": "live_public_content_check", "synthetic": False,
                  "report": {"operation": "check_content_claims", "status": "complete", "claims": [], "review_required": True}}
        response = MagicMock()
        response.status = 200
        response.read.return_value = json.dumps(result).encode()
        stdout, stderr = io.StringIO(), io.StringIO()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "claim-input.json"
            path.write_text(json.dumps(payload))
            with patch.dict(os.environ, {"SEO_ENGINE_API_TOKEN": "private-test-token",
                                      "SEO_ENGINE_BASE_URL": "https://api.example.com"}), \
                 patch("seo_engine.remote.urllib.request.build_opener") as opener, \
                 contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                opener.return_value.open.return_value.__enter__.return_value = response
                self.assertEqual(cli.main(["check-claims", "--input", str(path), "--approve-live-fetch"]), 3)
                opener.assert_not_called()
                self.assertEqual(cli.main(["check-claims", "--input", str(path), "--approve-live-fetch",
                                           "--approve-draft-upload"]), 0)
                request = opener.return_value.open.call_args.args[0]
        self.assertEqual(request.full_url, "https://api.example.com/v1/check-content-claims")
        self.assertEqual(json.loads(request.data), payload)
        self.assertNotIn("private-test-token", stdout.getvalue() + stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
