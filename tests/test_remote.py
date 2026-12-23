from __future__ import annotations

import contextlib
import io
import json
import os
import unittest
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError, URLError

from seo_engine import cli, remote

TOKEN = "secret-example-token"
TARGET = "https://shop.example.com/"


def response_body(status="partial"):
    return {
        "version": "0.1.0a1", "mode": "live_public", "synthetic": False,
        "request_id": "request-1", "report": {
            "status": status, "target": TARGET, "region": "Bengaluru",
            "collected_at": "2026-12-23T23:00:00Z", "coverage": {"urls_fetched": 1},
            "actions": [{"priority": "high", "finding": "Missing title", "action": "Add title",
                         "validation": "Check rendered title",
                         "evidence": [{"url": TARGET, "observed_at": "2026-12-23T23:00:00Z", "detail": "Title absent"}]}],
            "unavailable": ["Search volume"], "limitations": ["Raw HTML only"],
        },
    }


class RemoteClientTests(unittest.TestCase):
    def setUp(self):
        self.env = patch.dict(os.environ, {"SEO_ENGINE_API_TOKEN": TOKEN, "SEO_ENGINE_BASE_URL": "https://api.example.com/"}, clear=True)
        self.env.start()
        self.addCleanup(self.env.stop)
        self.transport = patch("seo_engine.remote.urllib.request.build_opener")
        self.opener = self.transport.start()
        self.addCleanup(self.transport.stop)
        self.response = MagicMock()
        self.response.status = 200
        self.response.read.return_value = json.dumps(response_body()).encode()
        self.opener.return_value.open.return_value.__enter__.return_value = self.response

    def run_remote(self, *args, main=remote.main):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            result = main(list(args))
        self.assertNotIn(TOKEN, out.getvalue() + err.getvalue())
        return result, out.getvalue(), err.getvalue()

    def test_request_contract_and_existing_cli_integration(self):
        code, out, err = self.run_remote("remote", TARGET, "--region", "Bengaluru", "--business", "Public florist", "--competitor", "https://other.example.com", "--max-pages", "4", "--approve-live-fetch", main=cli.main)
        self.assertEqual(code, 0)
        self.assertEqual(err, "")
        self.assertEqual(json.loads(out), response_body())
        req = self.opener.return_value.open.call_args.args[0]
        self.assertEqual(req.full_url, "https://api.example.com/v1/analyze")
        self.assertEqual(req.get_method(), "POST")
        self.assertEqual(req.get_header("Authorization"), f"Bearer {TOKEN}")
        self.assertEqual(json.loads(req.data), {"url": TARGET, "competitors": ["https://other.example.com"], "max_pages": 4, "region": "Bengaluru", "business": "Public florist"})
        self.assertEqual(self.opener.return_value.open.call_args.kwargs["timeout"], remote.TIMEOUT_SECONDS)
        self.assertIsInstance(self.opener.call_args.args[0], remote._NoRedirect)
        self.assertEqual(self.response.read.call_args.args[0], remote.MAX_RESPONSE_BYTES + 1)

    def test_markdown_includes_real_evidence_and_limits(self):
        code, out, _ = self.run_remote(TARGET, "--approve-live-fetch", "--format", "markdown")
        self.assertEqual(code, 0)
        self.assertIn("Missing title", out)
        self.assertIn(TARGET, out)
        self.assertIn("Check rendered title", out)
        self.assertIn("Search volume", out)
        self.assertIn("Raw HTML only", out)
        self.assertIn("partial", out)

    def test_approval_required_and_secret_not_printed(self):
        code, out, err = self.run_remote(TARGET)
        self.assertEqual(code, 3)
        self.assertEqual(out, "")
        self.assertIn("--approve-live-fetch", err)
        self.opener.assert_not_called()
        os.environ.pop(remote.TOKEN_ENV)
        code, _, err = self.run_remote(TARGET, "--approve-live-fetch")
        self.assertEqual(code, 2)
        self.assertIn(remote.TOKEN_ENV, err)
        self.opener.assert_not_called()

    def test_refuse_untrusted_url_forms_before_sending_token(self):
        for base in ("http://api.example.com", "https://user:pw@example.com", "https://example.com/extra", "https://example.com?token=" + TOKEN):
            os.environ[remote.BASE_URL_ENV] = base
            code, _, err = self.run_remote(TARGET, "--approve-live-fetch")
            self.assertEqual(code, 2)
            self.assertIn("trusted HTTPS origin", err)
        self.opener.assert_not_called()
        os.environ[remote.BASE_URL_ENV] = "https://api.example.com"
        code, _, _ = self.run_remote(TARGET + "?private=" + TOKEN, "--approve-live-fetch")
        self.assertEqual(code, 2)
        self.opener.assert_not_called()

    def test_http_failures_are_actionable_and_do_not_echo_sensitive_bodies(self):
        for status, code, message in ((401, 3, "authentication"), (404, 4, "not available"), (429, 4, "busy"), (504, 4, "timed out"), (302, 5, "redirected"), (400, 2, "rejected"), (500, 5, "failed")):
            with self.subTest(status=status):
                self.opener.return_value.open.side_effect = HTTPError("https://api.example.com/" + TOKEN, status, TOKEN, {}, io.BytesIO(TOKEN.encode()))
                actual, out, err = self.run_remote(TARGET, "--approve-live-fetch")
                self.assertEqual(actual, code)
                self.assertEqual(out, "")
                self.assertIn(message, err)

    def test_redirect_handler_does_not_forward_bearer(self):
        self.assertIsNone(remote._NoRedirect().redirect_request(None, None, 302, "redirect", {}, "https://other.example.com/"))

    def test_bounded_output_and_refused_fixture(self):
        for raw in (b"x" * (remote.MAX_RESPONSE_BYTES + 1), b"not json", b'{"mode":"fixture","synthetic":true,"report":{"status":"complete","actions":[]}}'):
            self.response.read.return_value = raw
            code, out, _ = self.run_remote(TARGET, "--approve-live-fetch")
            self.assertEqual(code, 5)
            self.assertEqual(out, "")

    def test_server_reflecting_secret_is_refused(self):
        body = response_body()
        body["unexpected"] = TOKEN
        self.response.read.return_value = json.dumps(body).encode()
        code, out, err = self.run_remote(TARGET, "--approve-live-fetch")
        self.assertEqual(code, 5)
        self.assertEqual(out, "")
        self.assertIn("credential", err)

    def test_unavailable_report_printed_and_transport_failure(self):
        self.response.read.return_value = json.dumps(response_body("unavailable")).encode()
        code, out, _ = self.run_remote(TARGET, "--approve-live-fetch")
        self.assertEqual(code, 4)
        self.assertEqual(json.loads(out)["report"]["status"], "unavailable")
        self.opener.return_value.open.side_effect = URLError(TOKEN)
        code, out, err = self.run_remote(TARGET, "--approve-live-fetch")
        self.assertEqual(code, 4)
        self.assertEqual(out, "")
        self.assertIn("Could not reach", err)


if __name__ == "__main__":
    unittest.main()
