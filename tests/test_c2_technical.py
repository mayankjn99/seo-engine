import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from seo_engine.audit_html import audit_site
from seo_engine.cache import FileCache
from seo_engine.config import load_config
from seo_engine.errors import PolicyRefusal
from seo_engine.extract import extract_pages
from seo_engine.fetch import fetch_public_text
from seo_engine.html_parse import parse_html, parse_html_lxml, parse_html_stdlib
from seo_engine.lighthouse import normalize_lighthouse
from seo_engine.policy import assert_safe_fetch_url, parse_public_url
from seo_engine.render import render_provider_status, render_url
from seo_engine.schema_validate import validate_instance
from seo_engine.sitemap import (
    expand_fixture_index,
    load_live_sitemap,
    membership_for,
    parse_sitemap_document,
)
from seo_engine.structured import extract_structured_data
from tests.helpers import REPO, load_json, run_cli

C2 = REPO / "fixtures" / "c2"
TEXTILE = C2 / "textile"
BAKERY = C2 / "bakery"
NESTED = C2 / "nested"
SITEMAPS = C2 / "sitemaps"
LIVE_CONFIG = REPO / "fixtures" / "c1" / "live-config.json"


DUAL_HTML = """<!DOCTYPE html><html><head>
<title>Donate</title>
<link rel="canonical" href="https://bengaluru-textiles.example.test/donate">
<link rel="canonical" href="https://bengaluru-textiles.example.test/">
</head><body><h1>Donate</h1></body></html>"""


class C2TechnicalTests(unittest.TestCase):
    def test_b06_dual_canonical_first_href_and_parsers(self) -> None:
        base = "https://bengaluru-textiles.example.test/donate"
        lxml_parsed = parse_html_lxml(DUAL_HTML, base)
        std_parsed = parse_html_stdlib(DUAL_HTML, base)
        default_parsed = parse_html(DUAL_HTML, base)
        for parsed in (lxml_parsed, std_parsed, default_parsed):
            self.assertEqual(parsed["canonical"], "https://bengaluru-textiles.example.test/donate")
            self.assertEqual(
                parsed["canonicals"],
                [
                    "https://bengaluru-textiles.example.test/donate",
                    "https://bengaluru-textiles.example.test/",
                ],
            )
            self.assertTrue(parsed["canonical_multiple"])
            self.assertEqual(parsed["canonical_count"], 2)

    def test_b06_relative_and_malformed_canonicals(self) -> None:
        relative = parse_html(
            '<html><head><link rel="canonical" href="/visit"></head><body><h1>Visit</h1></body></html>',
            "https://mysuru-bakery.example.test/visit",
        )
        self.assertEqual(relative["canonical"], "https://mysuru-bakery.example.test/visit")
        self.assertFalse(relative["canonical_malformed"])
        malformed = parse_html(
            '<html><head><link rel="canonical" href="::not-a-url"></head><body><h1>Menu</h1></body></html>',
            "https://mysuru-bakery.example.test/menu",
        )
        self.assertTrue(malformed["canonical_malformed"])
        self.assertIsNone(malformed["canonical"])

    def test_gold_fixture_audit_canonical_sitemap_render(self) -> None:
        textile_out = REPO / "artifacts" / "runs" / "c2-gold-textile"
        textile = run_cli(
            [
                "audit",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(TEXTILE),
                "--urls",
                str(TEXTILE / "urls.txt"),
                "--out",
                str(textile_out),
            ]
        )
        self.assertEqual(textile.returncode, 0, textile.stderr + textile.stdout)
        textile_report = load_json(textile_out / "audit-report.json")
        textile_tech = load_json(textile_out / "technical.json")
        validate_instance(textile_tech, "technical.schema.json")
        donate_issues = {
            item["issue_id"]
            for item in textile_report["issues"]
            if item["url"] == "https://bengaluru-textiles.example.test/donate"
        }
        self.assertIn("html.canonical.multiple", donate_issues)
        donate_page = next(
            page for page in textile_report["pages"] if page["url"] == "https://bengaluru-textiles.example.test/donate"
        )
        self.assertEqual(donate_page["canonical"], "https://bengaluru-textiles.example.test/donate")
        home = next(page for page in textile_report["pages"] if page["url"] == "https://bengaluru-textiles.example.test/")
        self.assertIsNone(home["in_sitemap"])
        private = next(
            page for page in textile_report["pages"] if page["url"] == "https://bengaluru-textiles.example.test/private"
        )
        self.assertTrue(any(item["issue_id"] == "html.robots.disallow" for item in textile_report["issues"]))
        self.assertIsNone(private.get("title"))
        drives = next(
            row for row in textile_tech["pages"] if row["url"] == "https://bengaluru-textiles.example.test/drives"
        )
        self.assertEqual(drives["render_status"], "render_required")
        self.assertIn(textile_report["rendered_vs_raw"], {"fixture", "raw_only"})
        self.assertFalse(textile_tech["render"]["working"])
        self.assertEqual(textile_tech["render"]["browser_smoke"], "deferred")

        bakery_out = REPO / "artifacts" / "runs" / "c2-gold-bakery"
        bakery = run_cli(
            [
                "audit",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(BAKERY),
                "--urls",
                str(BAKERY / "urls.txt"),
                "--out",
                str(bakery_out),
            ]
        )
        self.assertEqual(bakery.returncode, 0, bakery.stderr + bakery.stdout)
        bakery_report = load_json(bakery_out / "audit-report.json")
        bakery_tech = load_json(bakery_out / "technical.json")
        by_url = {page["url"]: page for page in bakery_report["pages"]}
        self.assertTrue(by_url["https://mysuru-bakery.example.test/"]["in_sitemap"])
        self.assertFalse(by_url["https://mysuru-bakery.example.test/secret-offer"]["in_sitemap"])
        visit_issues = {
            item["issue_id"]
            for item in bakery_report["issues"]
            if item["url"] == "https://mysuru-bakery.example.test/visit"
        }
        self.assertNotIn("html.canonical.missing", visit_issues)
        self.assertEqual(
            by_url["https://mysuru-bakery.example.test/visit"]["canonical"],
            "https://mysuru-bakery.example.test/visit",
        )
        menu_issues = {
            item["issue_id"]
            for item in bakery_report["issues"]
            if item["url"] == "https://mysuru-bakery.example.test/menu"
        }
        self.assertIn("html.canonical.malformed", menu_issues)
        cake_issues = {
            item["issue_id"]
            for item in bakery_report["issues"]
            if item["url"] == "https://mysuru-bakery.example.test/cakes"
        }
        self.assertIn("html.title.missing", cake_issues)
        self.assertEqual(bakery_tech["lighthouse"]["lab_vs_field"], "lab")
        self.assertFalse(bakery_tech["lighthouse"]["inp_invented"])
        self.assertTrue(bakery_report["pages"])
        self.assertEqual(bakery_report["lab_metrics"], [])
        blob = json.dumps(bakery_report)
        self.assertNotIn('"inp_ms": 0', blob)

    def test_b05_js_shell_extract_render_required(self) -> None:
        out = REPO / "artifacts" / "runs" / "c2-extract-textile"
        result = run_cli(
            [
                "extract",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(TEXTILE),
                "--urls",
                str(TEXTILE / "urls.txt"),
                "--set-source",
                "fixture",
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        record = load_json(out / "extraction-record.json")
        by_url = {page["source_url"]: page for page in record["pages"]}
        self.assertEqual(by_url["https://bengaluru-textiles.example.test/drives"]["fetch_status"], "render_required")
        self.assertEqual(by_url["https://bengaluru-textiles.example.test/private"]["fetch_status"], "skipped_robots")
        about = by_url["https://bengaluru-textiles.example.test/about"]
        self.assertIn(about["fetch_status"], {"ok", "malformed", "empty"})

        empty_html = "<html><head><title></title></head><body></body></html>"
        from seo_engine.html_parse import parse_html as parse
        from seo_engine.extract import _classify_extract_status

        parsed = parse(empty_html, "https://bengaluru-textiles.example.test/about")
        status = _classify_extract_status(
            fetch={"http_status": 200},
            html=empty_html,
            parsed=parsed,
            main_text="",
        )
        self.assertIn(status, {"empty", "blocked", "render_required"})
        self.assertNotEqual(status, "ok")

    def test_b07_xxe_size_nested_and_unknown_membership(self) -> None:
        xxe = parse_sitemap_document((SITEMAPS / "xxe.xml").read_text(encoding="utf-8"))
        self.assertFalse(xxe["ok"])
        self.assertEqual(xxe["error"], "xxe_or_dtd_rejected")
        oversized = parse_sitemap_document("<urlset>" + ("a" * (1_048_576 + 10)) + "</urlset>")
        self.assertFalse(oversized["ok"])
        self.assertEqual(oversized["error"], "oversized_xml")
        nested = expand_fixture_index(
            NESTED,
            (NESTED / "sitemap.xml").read_text(encoding="utf-8"),
            "https://mysuru-bakery.example.test/",
        )
        self.assertTrue(nested["known"])
        self.assertIn("https://mysuru-bakery.example.test/", nested["urls"])
        self.assertIsNone(membership_for("https://mysuru-bakery.example.test/", None))
        self.assertIsNot(membership_for("https://example.test/missing", None), False)

        def fake_fetch(url, **kwargs):
            if url.endswith("/sitemap.xml"):
                return {
                    "ok": True,
                    "text": (NESTED / "sitemap.xml").read_text(encoding="utf-8"),
                    "final_url": url,
                    "error": None,
                }
            if url.endswith("/sitemap-pages.xml"):
                return {
                    "ok": True,
                    "text": (NESTED / "sitemap-pages.xml").read_text(encoding="utf-8"),
                    "final_url": url,
                    "error": None,
                }
            return {"ok": False, "text": None, "error": "missing", "final_url": None}

        live = load_live_sitemap(
            origin="https://mysuru-bakery.example.test/",
            robots_text="Sitemap: https://mysuru-bakery.example.test/sitemap.xml\n",
            user_agent="seo-engine-test",
            timeout=2,
            fetch_fn=fake_fetch,
            resolve_dns=False,
        )
        self.assertTrue(live["known"])
        self.assertTrue(membership_for("https://mysuru-bakery.example.test/", live["urls"]))
        self.assertFalse(membership_for("https://mysuru-bakery.example.test/secret-offer", live["urls"]))

        def blocked_fetch(url, **kwargs):
            return {
                "ok": False,
                "text": None,
                "error": "unsafe_redirect:Private or loopback host refused",
                "final_url": url,
            }

        unknown = load_live_sitemap(
            origin="https://mysuru-bakery.example.test/",
            robots_text=None,
            user_agent="seo-engine-test",
            timeout=2,
            fetch_fn=blocked_fetch,
            resolve_dns=False,
        )
        self.assertFalse(unknown["known"])
        self.assertIsNone(unknown["urls"])
        self.assertIsNone(membership_for("https://mysuru-bakery.example.test/", unknown["urls"]))

        def failed_fetch(url, **kwargs):
            return {"ok": False, "text": None, "error": "http_403", "final_url": None}

        failed = load_live_sitemap(
            origin="https://bengaluru-textiles.example.test/",
            robots_text=None,
            user_agent="seo-engine-test",
            timeout=2,
            fetch_fn=failed_fetch,
            resolve_dns=False,
        )
        self.assertFalse(failed["known"])
        self.assertIsNone(membership_for("https://bengaluru-textiles.example.test/", failed["urls"]))

    def test_b07_live_audit_membership_mocked(self) -> None:
        html = (BAKERY / "pages" / "index.html").read_text(encoding="utf-8")
        url = "https://mysuru-bakery.example.test/"

        def fake_fetch(urls, **kwargs):
            return {
                "fetches": [
                    {
                        "url": urls[0],
                        "final_url": urls[0],
                        "retrieved_at": "2026-12-21T00:00:00Z",
                        "robots_status": "allowed",
                        "http_status": 200,
                        "redirect_chain": [],
                        "content_type": "text/html",
                        "render_mode": "raw_html",
                        "html_cache_path": "memory",
                        "error": None,
                        "cache_hit": False,
                        "bytes": len(html.encode("utf-8")),
                    }
                ],
                "coverage": {
                    "urls_requested": 1,
                    "urls_fetched": 1,
                    "urls_skipped_robots": 0,
                    "urls_failed": 0,
                    "notes": ["mocked"],
                },
                "_html_by_url": {urls[0]: html},
            }

        known = {
            "known": True,
            "urls": {url},
            "topics": [],
            "status": "parsed",
            "error": None,
            "source_urls": ["https://mysuru-bakery.example.test/sitemap.xml"],
        }
        out = REPO / "artifacts" / "runs" / "c2-live-sitemap"
        config = load_config(LIVE_CONFIG)
        with patch("seo_engine.audit_html.fetch_urls", side_effect=fake_fetch), patch(
            "seo_engine.audit_html._load_sitemap_membership", return_value=known
        ), patch("seo_engine.audit_html.lighthouse_available", return_value=False), patch(
            "seo_engine.audit_html.chrome_available", return_value=False
        ):
            report = audit_site(
                [url],
                mode="live_public",
                out_dir=out,
                run_id="c2-live-sitemap",
                config=config,
                fixture_dir=None,
                approve_live_fetch=True,
                target=url,
            )
        self.assertTrue(report["pages"][0]["in_sitemap"])
        self.assertEqual(report["pages"][0]["in_sitemap"], True)

        unknown = {
            "known": False,
            "urls": None,
            "topics": [],
            "status": "unknown",
            "error": "sitemap_fetch_failed",
            "source_urls": [],
        }
        unknown_out = REPO / "artifacts" / "runs" / "c2-live-sitemap-unknown"
        with patch("seo_engine.audit_html.fetch_urls", side_effect=fake_fetch), patch(
            "seo_engine.audit_html._load_sitemap_membership", return_value=unknown
        ), patch("seo_engine.audit_html.lighthouse_available", return_value=False), patch(
            "seo_engine.audit_html.chrome_available", return_value=False
        ):
            unknown_report = audit_site(
                [url],
                mode="live_public",
                out_dir=unknown_out,
                run_id="c2-live-unknown",
                config=config,
                fixture_dir=None,
                approve_live_fetch=True,
                target=url,
            )
        self.assertIsNone(unknown_report["pages"][0]["in_sitemap"])
        self.assertIsNot(unknown_report["pages"][0]["in_sitemap"], False)

    def test_b08_provider_unavailable_vs_fetch_failure_and_no_fake_inp(self) -> None:
        html = (BAKERY / "pages" / "index.html").read_text(encoding="utf-8")
        url = "https://mysuru-bakery.example.test/"

        def ok_fetch(urls, **kwargs):
            return {
                "fetches": [
                    {
                        "url": urls[0],
                        "final_url": urls[0],
                        "retrieved_at": "2026-12-21T00:00:00Z",
                        "robots_status": "allowed",
                        "http_status": 200,
                        "redirect_chain": [],
                        "content_type": "text/html",
                        "render_mode": "raw_html",
                        "html_cache_path": "memory",
                        "error": None,
                        "cache_hit": False,
                        "bytes": len(html.encode("utf-8")),
                    }
                ],
                "coverage": {
                    "urls_requested": 1,
                    "urls_fetched": 1,
                    "urls_skipped_robots": 0,
                    "urls_failed": 0,
                    "notes": ["mocked"],
                },
                "_html_by_url": {urls[0]: html},
            }

        def failed_fetch(urls, **kwargs):
            return {
                "fetches": [
                    {
                        "url": urls[0],
                        "final_url": None,
                        "retrieved_at": "2026-12-21T00:00:00Z",
                        "robots_status": "allowed",
                        "http_status": None,
                        "redirect_chain": [],
                        "content_type": None,
                        "render_mode": "raw_html",
                        "html_cache_path": None,
                        "error": "fetch_failed",
                        "cache_hit": False,
                        "bytes": None,
                    }
                ],
                "coverage": {
                    "urls_requested": 1,
                    "urls_fetched": 0,
                    "urls_skipped_robots": 0,
                    "urls_failed": 1,
                    "notes": ["mocked"],
                },
                "_html_by_url": {},
            }

        unknown_sitemap = {
            "known": False,
            "urls": None,
            "topics": [],
            "status": "unknown",
            "error": "mocked",
            "source_urls": [],
        }
        config = load_config(LIVE_CONFIG)
        ok_out = REPO / "artifacts" / "runs" / "c2-b08-provider"
        with patch("seo_engine.audit_html.fetch_urls", side_effect=ok_fetch), patch(
            "seo_engine.audit_html._load_sitemap_membership", return_value=unknown_sitemap
        ), patch("seo_engine.audit_html.lighthouse_available", return_value=False), patch(
            "seo_engine.audit_html.chrome_available", return_value=False
        ):
            report = audit_site(
                [url],
                mode="live_public",
                out_dir=ok_out,
                run_id="c2-b08-provider",
                config=config,
                fixture_dir=None,
                approve_live_fetch=True,
                target=url,
            )
        self.assertTrue(report["pages"])
        self.assertEqual(report["lab_metrics"], [])
        tech = load_json(ok_out / "technical.json")
        self.assertEqual(tech["lighthouse"]["reason"], "provider_unavailable")
        self.assertEqual(tech["lighthouse"]["lab_vs_field"], "lab")
        self.assertFalse(tech["lighthouse"]["inp_invented"])
        unavailable = {item["field"]: item for item in report["unavailable"]}
        self.assertIn("field_cwv", unavailable)
        self.assertIn("lab_metrics", unavailable)
        self.assertNotIn("html.fetch.failed", {item["issue_id"] for item in report["issues"]})

        fail_out = REPO / "artifacts" / "runs" / "c2-b08-fetch"
        with patch("seo_engine.audit_html.fetch_urls", side_effect=failed_fetch), patch(
            "seo_engine.audit_html._load_sitemap_membership", return_value=unknown_sitemap
        ), patch("seo_engine.audit_html.lighthouse_available", return_value=False), patch(
            "seo_engine.audit_html.chrome_available", return_value=False
        ):
            failed = audit_site(
                [url],
                mode="live_public",
                out_dir=fail_out,
                run_id="c2-b08-fetch",
                config=config,
                fixture_dir=None,
                approve_live_fetch=True,
                target=url,
            )
        self.assertIn("html.fetch.failed", {item["issue_id"] for item in failed["issues"]})
        fail_tech = load_json(fail_out / "technical.json")
        self.assertEqual(fail_tech["lighthouse"]["reason"], "html_fetch_failure")

        metric = normalize_lighthouse(
            {
                "lighthouseVersion": "13.9.1",
                "finalUrl": url,
                "fetchTime": "2026-12-21T00:00:00Z",
                "configSettings": {"formFactor": "mobile"},
                "audits": {
                    "largest-contentful-paint": {"numericValue": 1000},
                    "cumulative-layout-shift": {"numericValue": 0.01},
                },
                "categories": {"accessibility": {"score": 0.9}, "seo": {"score": 0.8}},
            }
        )
        self.assertEqual(metric["data_class"], "lab_metric")
        self.assertIsNone(metric["inp_ms"])

    def test_b09_playwright_stub_not_working(self) -> None:
        status = render_provider_status()
        self.assertEqual(status["status"], "unavailable")
        self.assertFalse(status["working"])
        fixture = render_url("https://bengaluru-textiles.example.test/drives", mode="fixture")
        self.assertEqual(fixture["status"], "unavailable")
        self.assertNotEqual(fixture["status"], "ok")
        live = render_url("https://bengaluru-textiles.example.test/drives", mode="live_public")
        self.assertEqual(live["status"], "unavailable")
        self.assertFalse(live.get("rows"))
        refused = render_url("http://127.0.0.1/drives", mode="live_public")
        self.assertEqual(refused["status"], "refused")

    def test_policy_central_url_gate_and_redirect_helper(self) -> None:
        with self.assertRaises(PolicyRefusal):
            parse_public_url("http://127.0.0.1/")
        with self.assertRaises(PolicyRefusal):
            parse_public_url("https://example.org:8443/")
        with self.assertRaises(PolicyRefusal):
            parse_public_url("https://user:pass@example.org/")
        with self.assertRaises(PolicyRefusal):
            parse_public_url("file:///etc/passwd")
        with self.assertRaises(PolicyRefusal):
            assert_safe_fetch_url("http://[fd12:3456:789a:1::1]/")
        parsed = parse_public_url("https://mysuru-bakery.example.test/")
        self.assertEqual(parsed.hostname, "mysuru-bakery.example.test")
        blocked = fetch_public_text(
            "http://169.254.169.254/latest/meta-data",
            user_agent="seo-engine-test",
            timeout=1,
            resolve_dns=False,
        )
        self.assertFalse(blocked["ok"])
        self.assertIn("policy:", blocked["error"] or "")

    def test_cache_does_not_reuse_across_modes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cache = FileCache(Path(tmp), enabled=True, execution_mode="live_public")
            cache.put(
                "https://mysuru-bakery.example.test/",
                "sitemap_xml",
                "ua",
                {"xml": "<urlset></urlset>"},
                execution_mode="live_public",
            )
            self.assertIsNotNone(
                cache.get(
                    "https://mysuru-bakery.example.test/",
                    "sitemap_xml",
                    "ua",
                    execution_mode="live_public",
                )
            )
            self.assertIsNone(
                cache.get(
                    "https://mysuru-bakery.example.test/",
                    "sitemap_xml",
                    "ua",
                    execution_mode="fixture",
                )
            )
            fixture_cache = FileCache(Path(tmp) / "fixture", enabled=True, execution_mode="fixture")
            fixture_cache.put(
                "https://mysuru-bakery.example.test/",
                "raw_html",
                "ua",
                {"html": "<html></html>"},
                execution_mode="fixture",
            )
            self.assertIsNone(
                fixture_cache.get(
                    "https://mysuru-bakery.example.test/",
                    "raw_html",
                    "ua",
                    execution_mode="fixture",
                )
            )

    def test_structured_extraction_is_not_validation(self) -> None:
        html = (BAKERY / "pages" / "index.html").read_text(encoding="utf-8")
        extract = extract_structured_data(html, "https://mysuru-bakery.example.test/")
        self.assertEqual(extract["data_class"], "extracted_structured_data")
        self.assertEqual(extract["validation_status"], "not_validated")

    def test_fixture_sitemap_path_still_works(self) -> None:
        out = REPO / "artifacts" / "runs" / "c2-legacy-sitemap"
        result = run_cli(
            [
                "audit",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(REPO / "fixtures" / "own-site"),
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        report = load_json(out / "audit-report.json")
        home = next(page for page in report["pages"] if page["url"] == "https://own.example.test/")
        self.assertTrue(home["in_sitemap"])
        copy = next(page for page in report["pages"] if page["url"] == "https://own.example.test/copy")
        self.assertFalse(copy["in_sitemap"])


if __name__ == "__main__":
    unittest.main()
