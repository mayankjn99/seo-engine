"""Hosted live path exercised entirely with a mocked HTTP transport."""
from __future__ import annotations

import socket
import threading
import time
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from seo_engine.errors import PolicyRefusal
from seo_engine.hosted_fetch import PublicCrawler, Response, _request, _resolve, public_url
from seo_engine.server import create_app

AUTH = {"Authorization": "Bearer local-test-token"}


class HostedApiTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(create_app("local-test-token"))

    def test_auth_and_input(self):
        self.assertEqual(self.client.post("/v1/analyze", json={"url": "https://example.com"}).status_code, 401)
        for body in ({}, {"url": "http://127.0.0.1"}, {"url": "http://100.64.0.1"},
                     {"url": "https://example.com?secret=abc"}, {"url": "https://example.com", "max_pages": True},
                     {"url": "https://example.com", "competitors": ["https://www.example.com"]},
                     {"url": "https://example.com", "file_path": "/etc/passwd"},
                     {"url": "https://example.com", "region": {}}):
            with self.subTest(body=body), patch("seo_engine.hosted_fetch._request") as transport:
                self.assertEqual(self.client.post("/v1/analyze", headers=AUTH, json=body).status_code, 400)
                transport.assert_not_called()

    def _sector(self, name, own_phrase, rival_phrase, region):
        own = f"https://{name}.example/"
        rival = f"https://other-{name}.example/"
        calls = []
        def transport(url, max_bytes, deadline):
            calls.append(url)
            if url.endswith("/robots.txt"):
                return Response(200, {"content-type": "text/plain"}, "User-agent: *\nDisallow: /private\n")
            html = {own: f'<html><body><h1>{own_phrase}</h1><p>{own_phrase} for customers in {region}.</p><a href="/more">Learn more</a><a href="/private">Private</a></body></html>',
                    own + "more": '<html><head><title>More information</title></head><body><h1>Useful information</h1><p>Additional information about our service.</p></body></html>',
                    rival: f'<html><head><title>Competitor</title></head><body><h1>{rival_phrase}</h1><p>{rival_phrase} is available to customers.</p><a href="{own}">Related site</a></body></html>'}.get(url)
            if html is None:
                self.fail(f"Unexpected fetch: {url}")
            return Response(200, {"content-type": "text/html"}, html)
        with patch("seo_engine.hosted_fetch._request", side_effect=transport), patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0):
            result = self.client.post("/v1/analyze", headers=AUTH, json={"url": own, "region": region, "business": own_phrase,
                "competitors": [rival], "max_pages": 3})
        self.assertEqual(result.status_code, 200, result.text)
        body = result.json()
        self.assertEqual(body["mode"], "live_public")
        self.assertFalse(body["synthetic"])
        report = body["report"]
        self.assertEqual(report["status"], "partial")  # robots-disallowed URL, faithfully reported
        self.assertEqual(report["coverage"]["own_extracted"], 2)
        self.assertNotIn(own + "private", calls)
        self.assertTrue(any(a["finding"] == "Missing page title" for a in report["actions"]))
        self.assertTrue(any(g["phrase"] == rival_phrase for g in report["keyword_gaps"]), report["keyword_gaps"])
        self.assertTrue(report["content_briefs"])
        self.assertTrue(report["geo_readiness"]["pages"][0]["region_exact_phrase_found"])
        self.assertEqual(report["backlinks"]["observed_links"][0]["target_url"], own)
        self.assertIn("measured_search_rankings", report["unavailable"])
        self.assertTrue(all(a["evidence"][0]["observed_at"] for a in report["actions"]))
        self.assertNotIn("fixture", result.text)
        return result.text

    def test_two_distinct_sectors(self):
        bakery = self._sector("bakery", "Custom cakes", "Sourdough bread classes", "Delhi")
        textile = self._sector("textile", "Used clothes donation", "Textile repair workshops", "Pune")
        self.assertNotIn("Textile repair", bakery)
        self.assertNotIn("Sourdough bread", textile)

    def test_unavailable_robots_never_fetches_page(self):
        with patch("seo_engine.hosted_fetch._request", return_value=Response(503, {}, "")) as transport:
            result = self.client.post("/v1/analyze", headers=AUTH, json={"url": "https://example.com"})
        self.assertEqual(result.status_code, 200, result.text)
        self.assertEqual(result.json()["report"]["status"], "unavailable")
        self.assertEqual(transport.call_count, 1)
        self.assertTrue(transport.call_args.args[0].endswith("/robots.txt"))

    def test_shared_concurrency(self):
        started, release = threading.Event(), threading.Event()
        def wait(_):
            started.set()
            release.wait(3)
            return {"status": "complete"}
        responses = []
        with patch("seo_engine.server.run_analysis", side_effect=wait):
            worker = threading.Thread(target=lambda: responses.append(self.client.post("/v1/analyze", headers=AUTH, json={"url": "https://example.com"})))
            worker.start()
            self.assertTrue(started.wait(2))
            try:
                self.assertEqual(self.client.post("/v1/fixture-audit", headers=AUTH, json={}).status_code, 429)
                self.assertEqual(self.client.get("/healthz").status_code, 200)
            finally:
                release.set()
                worker.join(5)
        self.assertEqual(responses[0].status_code, 200)


class HostedTransportTests(unittest.TestCase):
    def test_mixed_dns_rejected_before_connect(self):
        records = [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("8.8.8.8", 443)),
                   (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("169.254.169.254", 443))]
        with patch("seo_engine.hosted_fetch.socket.getaddrinfo", return_value=records):
            with self.assertRaises(PolicyRefusal):
                _resolve("example.com", 443, time.monotonic() + 1)

    def test_redirect_private_and_cross_site_never_fetched(self):
        for target in ("http://127.0.0.1/", "http://100.64.0.1/", "https://another.example/", "http://example.com/"):
            with self.subTest(target=target):
                calls = []
                def fake(url, *_):
                    calls.append(url)
                    if url.endswith("/robots.txt"):
                        return Response(404, {}, "")
                    return Response(302, {"location": target}, "")
                with patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0):
                    row = PublicCrawler(fake).page("https://example.com/")
                self.assertIsNotNone(row["error"])
                self.assertEqual(calls, ["https://example.com/robots.txt", "https://example.com/"])

    def test_redirect_rechecks_robots(self):
        calls = []
        def fake(url, *_):
            calls.append(url)
            if url == "https://example.com/robots.txt":
                return Response(404, {}, "")
            if url == "https://example.com/":
                return Response(302, {"location": "https://www.example.com/"}, "")
            if url == "https://www.example.com/robots.txt":
                return Response(200, {"content-type": "text/plain"}, "User-agent: *\nDisallow: /\n")
            self.fail(url)
        with patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0):
            row = PublicCrawler(fake).page("https://example.com/")
        self.assertEqual(row["robots_status"], "disallowed")
        self.assertEqual(len(calls), 3)

    def test_request_budget(self):
        crawler = PublicCrawler(lambda *_: Response(404, {}, ""))
        with patch("seo_engine.hosted_fetch.MAX_REQUESTS", 1), patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0):
            row = crawler.page("https://example.com/")
        self.assertEqual(crawler.requests, 1)
        self.assertIn("budget", row["error"])

    def test_tls_connection_is_pinned_and_keeps_hostname(self):
        with patch("seo_engine.hosted_fetch._resolve", return_value=("8.8.8.8", 443)), \
             patch("seo_engine.hosted_fetch.socket.socket") as socket_factory, \
             patch("seo_engine.hosted_fetch.ssl.create_default_context") as tls_context, \
             patch("seo_engine.hosted_fetch.http.client.HTTPConnection") as http_connection:
            sock = socket_factory.return_value
            response = http_connection.return_value.getresponse.return_value
            response.status = 200
            response.getheaders.return_value = [("Content-type", "text/html")]
            response.read.return_value = b"<html></html>"
            result = _request("https://example.com/", 1000, time.monotonic() + 1)
            sock.connect.assert_called_once_with(("8.8.8.8", 443))
            tls_context.return_value.wrap_socket.assert_called_once_with(sock, server_hostname="example.com", do_handshake_on_connect=False)
            self.assertEqual(result.status, 200)
            self.assertEqual(http_connection.return_value.request.call_args.kwargs["headers"]["Host"], "example.com")


if __name__ == "__main__":
    unittest.main()
