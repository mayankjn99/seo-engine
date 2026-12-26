"""Content evidence is bounded and never masquerades as generated or published copy."""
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


class ContentPacketTests(unittest.TestCase):
    def test_content_only_and_source_evidence(self):
        client = TestClient(create_app("local-test-token"))
        calls = []
        def transport(url, *_):
            calls.append(url)
            if url.endswith("/robots.txt"):
                return Response(200, {"content-type": "text/plain"}, "User-agent: *\nDisallow: /private\n")
            if url.endswith("/about"):
                return Response(200, {"content-type": "text/html"},
                                '<html lang="en"><head><title>About the bakery</title></head><body><main><h1>Our bakers</h1><p>' +
                                'Meet the people who make our bread. ' * 8 + '</p></main></body></html>')
            if url == "https://bakery.example/":
                return Response(200, {"content-type": "text/html"},
                                '<html lang="en"><head><title>Bakery</title></head><body><main><h1>Fresh bread</h1><p>' +
                                'Our bakery makes bread daily. ' * 9 + '</p><a href="/about">About</a><a href="/private">Private</a></main></body></html>')
            self.fail(f"Unexpected request: {url}")
        with patch("seo_engine.hosted_fetch._request", side_effect=transport), \
             patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0), \
             patch("seo_engine.server.run_analysis") as analysis, \
             patch("seo_engine.server.run_jev_audit") as jev:
            response = client.post("/v1/content-packet", headers=AUTH,
                                   json={"url": "https://bakery.example/", "channels": ["article", "reddit"]})
        self.assertEqual(response.status_code, 200, response.text)
        report = response.json()["report"]
        self.assertEqual(report["operation"], "content_packet")
        self.assertEqual(report["coverage"]["briefs"], 2)
        self.assertFalse(report["drafts_generated"])
        self.assertEqual([t["channel"] for t in report["draft_tasks"]], ["article", "reddit"])
        self.assertTrue(all(b["evidence"][0]["url"] and b["evidence"][0]["observed_at"] for b in report["briefs"]))
        self.assertNotIn("https://bakery.example/private", calls)
        analysis.assert_not_called()
        jev.assert_not_called()

    def test_rejects_untrusted_inputs_and_unavailable_robots(self):
        client = TestClient(create_app("local-test-token"))
        self.assertEqual(client.post("/v1/content-packet", json={"url": "https://example.com/"}).status_code, 401)
        with patch("seo_engine.hosted_fetch._request") as transport:
            for body in ({"url": "http://127.0.0.1/"}, {"url": "https://example.com/", "llm_key": "secret"},
                         {"url": "https://example.com/", "channels": ["reddit", "reddit"]},
                         {"url": "https://example.com/", "channels": ["tiktok"]}):
                with self.subTest(body=body):
                    self.assertEqual(client.post("/v1/content-packet", headers=AUTH, json=body).status_code, 400)
            transport.assert_not_called()
        with patch("seo_engine.hosted_fetch._request", return_value=Response(503, {}, "")) as transport:
            response = client.post("/v1/content-packet", headers=AUTH, json={"url": "https://example.com/"})
        self.assertEqual(response.status_code, 200, response.text)
        report = response.json()["report"]
        self.assertEqual(report["status"], "unavailable")
        self.assertEqual(report["briefs"], [])
        self.assertEqual(transport.call_count, 1)

    def test_cli_requests_only_selected_content_channels(self):
        result = {"mode": "live_public_content_evidence", "synthetic": False,
                  "report": {"operation": "content_packet", "status": "complete", "briefs": [],
                             "draft_tasks": [], "drafts_generated": False}}
        response = MagicMock()
        response.status = 200
        response.read.return_value = json.dumps(result).encode()
        stdout = io.StringIO()
        with patch.dict(os.environ, {"SEO_ENGINE_API_TOKEN": "private-test-token",
                                  "SEO_ENGINE_BASE_URL": "https://api.example.com"}), \
             patch("seo_engine.remote.urllib.request.build_opener") as opener, \
             contextlib.redirect_stdout(stdout):
            opener.return_value.open.return_value.__enter__.return_value = response
            self.assertEqual(cli.main(["content", "https://example.com/", "--channel", "reddit",
                                       "--approve-live-fetch"]), 0)
            request = opener.return_value.open.call_args.args[0]
        self.assertEqual(request.full_url, "https://api.example.com/v1/content-packet")
        self.assertEqual(json.loads(request.data)["channels"], ["reddit"])
        self.assertNotIn("private-test-token", stdout.getvalue())


if __name__ == "__main__":
    unittest.main()
