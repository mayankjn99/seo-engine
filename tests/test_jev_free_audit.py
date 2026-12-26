"""The hosted Jev operation invokes only bounded keyless rule analysis."""
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from seo_engine.hosted_fetch import Response
from seo_engine.server import create_app


AUTH = {"Authorization": "Bearer test-token"}


class JevFreeAuditTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(create_app("test-token"))

    def test_keyless_page_rules_and_robots_boundary(self):
        calls = []

        def transport(url, *_):
            calls.append(url)
            if url.endswith("/robots.txt"):
                return Response(200, {"content-type": "text/plain"}, "User-agent: *\nDisallow: /private\n")
            if url.endswith("/about"):
                return Response(200, {"content-type": "text/html"},
                                '<html lang="en"><head><title>Repeated title</title><meta name="description" content="Same"></head><body><h2>About</h2><p>About the service.</p></body></html>')
            if url == "https://example.com/":
                return Response(200, {"content-type": "text/html"},
                                '<html lang="en"><head><title>Repeated title</title><meta name="description" content="Same"></head><body><h1>Home</h1><a href="/about">About</a><a href="/private">Private</a></body></html>')
            self.fail(f"Unexpected request: {url}")

        with patch("seo_engine.hosted_fetch._request", side_effect=transport), patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0), \
             patch("seo_engine.server.run_analysis") as other_analysis:
            response = self.client.post("/v1/jev-free-audit", headers=AUTH,
                                        json={"url": "https://example.com/", "max_pages": 3})
        self.assertEqual(response.status_code, 200, response.text)
        report = response.json()["report"]
        self.assertEqual(report["operation"], "jev_free_audit")
        self.assertEqual(report["coverage"]["extracted"], 2)
        self.assertEqual(report["coverage"]["requests_used"], 3)
        self.assertNotIn("https://example.com/private", calls)
        self.assertEqual({"title_duplicate", "meta_duplicate", "h1_missing", "canonical_missing"} -
                         {f["id"] for f in report["findings"]}, set())
        self.assertNotIn("sitemap_missing", {f["id"] for f in report["findings"]})
        self.assertIn("jev_semantic_judgments", report["unavailable"])
        other_analysis.assert_not_called()

    def test_auth_and_untrusted_inputs(self):
        self.assertEqual(self.client.post("/v1/jev-free-audit", json={"url": "https://example.com/"}).status_code, 401)
        bad = ({"url": "http://127.0.0.1/"}, {"url": "https://example.com/?secret=1"},
               {"url": "https://example.com/", "max_pages": 20},
               {"url": "https://example.com/", "llm_key": "secret"})
        with patch("seo_engine.hosted_fetch._request") as transport:
            for body in bad:
                with self.subTest(body=body):
                    self.assertEqual(self.client.post("/v1/jev-free-audit", headers=AUTH, json=body).status_code, 400)
            transport.assert_not_called()

    def test_unavailable_robots_stops_before_page_fetch(self):
        with patch("seo_engine.hosted_fetch._request", return_value=Response(503, {}, "")) as transport:
            response = self.client.post("/v1/jev-free-audit", headers=AUTH, json={"url": "https://example.com/"})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()["report"]["status"], "unavailable")
        self.assertEqual(response.json()["report"]["findings"], [])
        self.assertEqual(transport.call_count, 1)


if __name__ == "__main__":
    unittest.main()
