import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from seo_engine.audit_html import audit_site
from seo_engine.config import load_config
from seo_engine.envelope import default_cost
from seo_engine.extract import extract_pages
from seo_engine.gap import build_gap_report
from seo_engine.geo import build_geo_log, classify_fact_match
from seo_engine.opportunities import build_opportunity_report
from seo_engine.schema_validate import validate_jsonl
from seo_engine.terms import extract_terms
from tests.helpers import REPO, load_json, run_cli

C1 = REPO / "fixtures" / "c1"
OWN = C1 / "own-site"
LIVE_CONFIG = C1 / "live-config.json"


FIXTURE_HOST_MARKERS = (
    "own.example.test",
    "competitor.example.test",
    "bench.example.test",
)


def _blob_has_fixture_host(payload: object) -> bool:
    blob = json.dumps(payload) if not isinstance(payload, str) else payload
    lowered = blob.lower()
    return any(marker in lowered for marker in FIXTURE_HOST_MARKERS)


def _assert_no_fixture_host_leak(test: unittest.TestCase, result: subprocess.CompletedProcess[str], out: Path) -> None:
    combined = f"{result.stdout}\n{result.stderr}"
    for marker in FIXTURE_HOST_MARKERS:
        test.assertNotIn(marker, combined)
    if not out.exists():
        return
    for path in out.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix not in {".json", ".jsonl", ".txt", ".html"}:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for marker in FIXTURE_HOST_MARKERS:
            test.assertNotIn(marker, text, f"{path} leaked {marker}")


class C1CorrectnessTests(unittest.TestCase):
    def test_b01_live_config_only_refuses_checkout(self) -> None:
        out = REPO / "artifacts" / "runs" / "c1-b01-config-only"
        result = run_cli(
            [
                "run",
                "--mode",
                "live_public",
                "--approve-live-fetch",
                "--out",
                str(out),
            ]
        )
        self.assertIn(result.returncode, {2, 3}, result.stderr + result.stdout)
        _assert_no_fixture_host_leak(self, result, out)

    def test_b01_live_fixture_urls_refused(self) -> None:
        out = REPO / "artifacts" / "runs" / "c1-b01-fixture-urls"
        result = run_cli(
            [
                "run",
                "--config",
                str(LIVE_CONFIG),
                "--mode",
                "live_public",
                "--approve-live-fetch",
                "--urls",
                str(REPO / "fixtures" / "own-site" / "urls.txt"),
                "--out",
                str(out),
            ]
        )
        self.assertIn(result.returncode, {2, 3}, result.stderr + result.stdout)
        _assert_no_fixture_host_leak(self, result, out)

    def test_b01_malicious_path_and_mode_mismatch(self) -> None:
        traversal = REPO / "artifacts" / "runs" / "c1-b01-traversal.txt"
        traversal.parent.mkdir(parents=True, exist_ok=True)
        traversal.write_text("https://own.example.test/\n", encoding="utf-8")
        sneaky = REPO / "artifacts" / "runs" / ".." / "runs" / "c1-b01-traversal.txt"
        out = REPO / "artifacts" / "runs" / "c1-b01-malicious"
        malicious = run_cli(
            [
                "fetch",
                "--config",
                str(LIVE_CONFIG),
                "--mode",
                "live_public",
                "--approve-live-fetch",
                "--urls",
                str(sneaky),
                "--out",
                str(out),
            ]
        )
        self.assertIn(malicious.returncode, {2, 3}, malicious.stderr + malicious.stdout)
        _assert_no_fixture_host_leak(self, malicious, out)
        mismatch = run_cli(
            [
                "run",
                "--config",
                str(LIVE_CONFIG),
                "--mode",
                "fixture",
                "--out",
                str(REPO / "artifacts" / "runs" / "c1-b01-mismatch"),
            ]
        )
        self.assertIn(mismatch.returncode, {2, 3}, mismatch.stderr + mismatch.stdout)

    def test_b01_installed_wheel_config_only_refuses(self) -> None:
        with tempfile.TemporaryDirectory(prefix="c1-wheel-") as tmp:
            tmp_path = Path(tmp)
            dist = tmp_path / "dist"
            dist.mkdir()
            build = subprocess.run(
                [sys.executable, "-m", "pip", "wheel", str(REPO), "-w", str(dist), "--no-deps"],
                capture_output=True,
                text=True,
                check=False,
            )
            if build.returncode != 0:
                self.skipTest(f"wheel build unavailable: {build.stderr}")
            wheels = list(dist.glob("seo_engine-*.whl"))
            self.assertTrue(wheels, build.stdout + build.stderr)
            venv_dir = tmp_path / "venv"
            subprocess.run([sys.executable, "-m", "venv", str(venv_dir)], check=True)
            pip = venv_dir / "bin" / "pip"
            python = venv_dir / "bin" / "python"
            install = subprocess.run(
                [str(pip), "install", str(wheels[0])],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(install.returncode, 0, install.stderr)
            out = tmp_path / "live-out"
            env = os.environ.copy()
            env.pop("PYTHONPATH", None)
            result = subprocess.run(
                [
                    str(python),
                    "-m",
                    "seo_engine",
                    "run",
                    "--mode",
                    "live_public",
                    "--approve-live-fetch",
                    "--out",
                    str(out),
                ],
                cwd=str(tmp_path),
                capture_output=True,
                text=True,
                env=env,
                check=False,
            )
            self.assertIn(result.returncode, {2, 3}, result.stderr + result.stdout)
            _assert_no_fixture_host_leak(self, result, out)
            probe = subprocess.run(
                [
                    str(python),
                    "-c",
                    "import seo_engine, seo_engine.paths as p; print(seo_engine.__file__); print(p.is_source_checkout())",
                ],
                cwd=str(tmp_path),
                capture_output=True,
                text=True,
                check=False,
                env=env,
            )
            self.assertEqual(probe.returncode, 0, probe.stderr)
            location, checkout_flag = probe.stdout.strip().splitlines()
            self.assertIn("site-packages", location)
            self.assertEqual(checkout_flag, "False", probe.stderr)
            self.assertNotIn(str(REPO / "seo_engine"), location)

    def test_b02_live_gap_not_tagged_fixture_and_mixed_rejected(self) -> None:
        live_own = {
            "execution_mode": "live_public",
            "evidence_tag": "verified_source_observation",
            "target": "https://public-site.example.org/",
            "pages": [
                {
                    "source_url": "https://public-site.example.org/",
                    "terms": [{"text": "textile recycling", "data_class": "extracted_page_term"}],
                    "sitemap_topics": [],
                }
            ],
        }
        live_comp = {
            "execution_mode": "live_public",
            "evidence_tag": "verified_source_observation",
            "pages": [
                {
                    "source_url": "https://competitor-site.example.org/guide",
                    "terms": [{"text": "apartment pickup", "data_class": "extracted_page_term"}],
                    "sitemap_topics": [],
                }
            ],
        }
        fixture_own = dict(live_own)
        fixture_own["execution_mode"] = "fixture"
        fixture_own["evidence_tag"] = "fixture"
        out = REPO / "artifacts" / "runs" / "c1-b02-gap"
        report = build_gap_report(
            own=live_own,
            competitors=live_comp,
            seeds_path=None,
            gsc_rows=[],
            out_dir=out,
            run_id="c1-b02",
            execution_mode="fixture",
        )
        self.assertNotEqual(report["evidence_tag"], "fixture")
        self.assertEqual(report["execution_mode"], "live_public")
        with self.assertRaises(Exception):
            build_gap_report(
                own=fixture_own,
                competitors=live_comp,
                seeds_path=None,
                gsc_rows=[],
                out_dir=out / "mixed",
                run_id="c1-b02-mixed",
                execution_mode="live_public",
            )

    def test_b02_opportunities_inherit_live_provenance(self) -> None:
        audit = {
            "execution_mode": "live_public",
            "evidence_tag": "verified_source_observation",
            "target": "https://public-site.example.org/",
            "issues": [
                {
                    "issue_id": "html.title.missing",
                    "url": "https://public-site.example.org/",
                    "severity": "error",
                    "message": "Title missing",
                    "collected_at": "2026-12-21T00:00:00Z",
                }
            ],
            "pages": [{"url": "https://public-site.example.org/", "title": None, "h1": []}],
            "crawled_urls": ["https://public-site.example.org/"],
        }
        gap = {
            "execution_mode": "live_public",
            "evidence_tag": "verified_source_observation",
            "rows": [],
        }
        out = REPO / "artifacts" / "runs" / "c1-b02-opp"
        report = build_opportunity_report(
            audit=audit,
            gap=gap,
            facts_path=None,
            out_dir=out,
            run_id="c1-b02-opp",
            execution_mode="fixture",
        )
        self.assertNotEqual(report["evidence_tag"], "fixture")
        self.assertEqual(report["execution_mode"], "live_public")

    def test_b03_live_geo_estimates_default_empty(self) -> None:
        out = REPO / "artifacts" / "runs" / "c1-b03-geo"
        result = run_cli(
            [
                "geo",
                "--config",
                str(LIVE_CONFIG),
                "--mode",
                "live_public",
                "--geo-mode",
                "manual",
                "--prompts",
                str(C1 / "geo" / "prompts.json"),
                "--observations",
                str(C1 / "geo" / "observations.json"),
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        report = load_json(out / "geo-prompt-log.json")
        self.assertEqual(report["estimates"], [])
        self.assertNotEqual(report["evidence_tag"], "fixture")
        fixture_out = REPO / "artifacts" / "runs" / "c1-b03-fixture-geo"
        fixture = run_cli(
            [
                "geo",
                "--mode",
                "fixture",
                "--geo-mode",
                "fixture",
                "--prompts",
                str(REPO / "fixtures" / "geo" / "prompts.json"),
                "--observations",
                str(REPO / "fixtures" / "geo" / "observations.json"),
                "--estimates",
                str(REPO / "fixtures" / "geo" / "estimates.json"),
                "--out",
                str(fixture_out),
            ]
        )
        self.assertEqual(fixture.returncode, 0, fixture.stderr)
        fixture_report = load_json(fixture_out / "geo-prompt-log.json")
        self.assertTrue(fixture_report["estimates"])

    def test_b04_live_terms_are_lexical_not_fixture_stub(self) -> None:
        terms, info = extract_terms(
            title="Clothes donation guide",
            headings=[{"level": 1, "text": "Clothes donation guide"}],
            main_text="Clothes donation pickup preparation and textile recycling notes.",
            mode="live_public",
            config={"term_extraction": {"enabled": True, "fixture_stub_embeddings": True}},
        )
        self.assertFalse(info["stub"])
        self.assertEqual(info["model_name"], "lexical-ngram")
        self.assertTrue(terms)
        for term in terms:
            self.assertNotEqual(term.get("model_name"), "fixture-stub")
            self.assertEqual(term["data_class"], "extracted_page_term")
        lexical = [term for term in terms if term.get("source") == "main_text"]
        self.assertTrue(lexical)
        self.assertTrue(all(term.get("model_name") == "lexical-ngram" for term in lexical))

    def test_b05_empty_blocked_render_robots_malformed_distinct(self) -> None:
        out = REPO / "artifacts" / "runs" / "c1-b05-extract"
        result = run_cli(
            [
                "extract",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(OWN),
                "--urls",
                str(OWN / "urls.txt"),
                "--set-source",
                "fixture",
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        record = load_json(out / "extraction-record.json")
        by_url = {page["source_url"]: page for page in record["pages"]}
        empty = by_url["https://own.example.test/empty"]
        blocked = by_url["https://own.example.test/blocked"]
        shell = by_url["https://own.example.test/js-shell"]
        malformed = by_url["https://own.example.test/malformed"]
        private = by_url["https://own.example.test/private"]
        self.assertIn(empty["fetch_status"], {"empty", "blocked", "render_required"})
        self.assertNotEqual(empty["fetch_status"], "ok")
        self.assertEqual(blocked["fetch_status"], "blocked")
        self.assertEqual(shell["fetch_status"], "render_required")
        self.assertEqual(private["fetch_status"], "skipped_robots")
        self.assertNotEqual(private["fetch_status"], empty["fetch_status"])
        self.assertIn(malformed["fetch_status"], {"ok", "malformed"})
        self.assertNotEqual(malformed["fetch_status"], "skipped_robots")
        self.assertNotEqual(malformed["fetch_status"], empty["fetch_status"])

    def test_b08_lighthouse_absent_keeps_pages_exit_partial(self) -> None:
        html = (REPO / "fixtures" / "own-site" / "pages" / "index.html").read_text(encoding="utf-8")
        url = "https://public-site.example.org/"

        def fake_fetch(urls, **kwargs):
            fetches = []
            html_by_url = {}
            for item in urls:
                fetches.append(
                    {
                        "url": item,
                        "final_url": item,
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
                )
                html_by_url[item] = html.replace("https://own.example.test/", "https://public-site.example.org/")
            return {
                "fetches": fetches,
                "coverage": {
                    "urls_requested": len(urls),
                    "urls_fetched": len(urls),
                    "urls_skipped_robots": 0,
                    "urls_failed": 0,
                    "notes": ["mocked"],
                },
                "_html_by_url": html_by_url,
            }

        out = REPO / "artifacts" / "runs" / "c1-b08-audit"
        config = load_config(LIVE_CONFIG)
        unknown_sitemap = {
            "known": False,
            "urls": None,
            "topics": [],
            "status": "unknown",
            "error": "mocked",
            "source_urls": [],
        }
        with patch("seo_engine.audit_html.fetch_urls", side_effect=fake_fetch), patch(
            "seo_engine.audit_html.lighthouse_available", return_value=False
        ), patch("seo_engine.audit_html.chrome_available", return_value=False), patch(
            "seo_engine.audit_html._load_sitemap_membership", return_value=unknown_sitemap
        ):
            report = audit_site(
                [url],
                mode="live_public",
                out_dir=out,
                run_id="c1-b08",
                config=config,
                fixture_dir=None,
                approve_live_fetch=True,
                target=url,
            )
        self.assertTrue(report["pages"])
        self.assertEqual(report["pages"][0]["url"], url)
        self.assertEqual(report["lab_metrics"], [])
        unavailable = {item["field"]: item for item in report["unavailable"]}
        self.assertIn("lab_metrics", unavailable)
        self.assertEqual(unavailable["lab_metrics"]["reason"], "tool_not_run")
        self.assertTrue(report.get("_partial"))
        self.assertNotIn("html.fetch.failed", {item["issue_id"] for item in report["issues"]})
        blob = json.dumps(report)
        self.assertNotIn('"inp_ms": 0', blob)
        self.assertFalse(any(metric.get("inp_ms") not in {None} for metric in report["lab_metrics"]))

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

        fail_out = REPO / "artifacts" / "runs" / "c1-b08-fetch-fail"
        with patch("seo_engine.audit_html.fetch_urls", side_effect=failed_fetch), patch(
            "seo_engine.audit_html.lighthouse_available", return_value=False
        ), patch("seo_engine.audit_html.chrome_available", return_value=False), patch(
            "seo_engine.audit_html._load_sitemap_membership", return_value=unknown_sitemap
        ):
            failed = audit_site(
                [url],
                mode="live_public",
                out_dir=fail_out,
                run_id="c1-b08-fail",
                config=config,
                fixture_dir=None,
                approve_live_fetch=True,
                target=url,
            )
        self.assertIn("html.fetch.failed", {item["issue_id"] for item in failed["issues"]})
        self.assertTrue(any(item.get("field") == "lab_metrics" for item in failed["unavailable"]))

    def test_b08_cli_audit_live_mocked_returns_4(self) -> None:
        html = (
            "<html><head><title>Ok</title><meta name='description' content='d'>"
            "<link rel='canonical' href='https://public-site.example.org/'></head>"
            "<body><h1>Ok</h1><p>Enough text for extraction.</p></body></html>"
        )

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
                        "bytes": len(html),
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

        urls = REPO / "artifacts" / "runs" / "c1-b08-urls.txt"
        urls.parent.mkdir(parents=True, exist_ok=True)
        urls.write_text("https://public-site.example.org/\n", encoding="utf-8")
        out = REPO / "artifacts" / "runs" / "c1-b08-cli"
        from seo_engine.cli import main

        unknown_sitemap = {
            "known": False,
            "urls": None,
            "topics": [],
            "status": "unknown",
            "error": "mocked",
            "source_urls": [],
        }
        with patch("seo_engine.audit_html.fetch_urls", side_effect=fake_fetch), patch(
            "seo_engine.audit_html.lighthouse_available", return_value=False
        ), patch("seo_engine.audit_html.chrome_available", return_value=False), patch(
            "seo_engine.audit_html._load_sitemap_membership", return_value=unknown_sitemap
        ):
            code = main(
                [
                    "audit",
                    "--config",
                    str(LIVE_CONFIG),
                    "--mode",
                    "live_public",
                    "--approve-live-fetch",
                    "--urls",
                    str(urls),
                    "--out",
                    str(out),
                ]
            )
        self.assertEqual(code, 4)
        report = load_json(out / "audit-report.json")
        self.assertTrue(report["pages"])
        self.assertEqual(report["lab_metrics"], [])

    def test_b10_hat_negation_needs_review_and_parse_base(self) -> None:
        self.assertIn(classify_fact_match("hat", "Read that donation guide before visiting."), {"fail", "needs_review"})
        self.assertNotEqual(classify_fact_match("hat", "Read that donation guide before visiting."), "pass")
        self.assertEqual(
            classify_fact_match("Home delivery is not offered", "Home delivery is not offered."),
            "needs_review",
        )
        self.assertNotEqual(
            classify_fact_match("Home delivery is not offered", "Home delivery is not offered."),
            "fail",
        )
        self.assertIn(
            classify_fact_match("Home delivery is offered", "Home delivery is not offered."),
            {"fail", "needs_review"},
        )
        self.assertNotEqual(
            classify_fact_match("Home delivery is offered", "Home delivery is not offered."),
            "pass",
        )
        self.assertIn(
            classify_fact_match("Home delivery is not offered", "Home delivery is offered."),
            {"fail", "needs_review"},
        )
        self.assertNotEqual(
            classify_fact_match("Home delivery is not offered", "Home delivery is offered."),
            "pass",
        )
        audit_out = REPO / "artifacts" / "runs" / "c1-b10-audit"
        audit = run_cli(
            [
                "audit",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(OWN),
                "--urls",
                str(OWN / "urls.txt"),
                "--out",
                str(audit_out),
            ]
        )
        self.assertEqual(audit.returncode, 0, audit.stderr)
        html_dir = audit_out / "html"
        about_html = next(html_dir.glob("*about*.html"))
        parsed_text = about_html.read_text(encoding="utf-8")
        self.assertIn('href="/visit"', parsed_text)
        out = REPO / "artifacts" / "runs" / "c1-b10-geo"
        result = run_cli(
            [
                "geo",
                "--mode",
                "fixture",
                "--geo-mode",
                "fixture",
                "--prompts",
                str(C1 / "geo" / "prompts.json"),
                "--observations",
                str(C1 / "geo" / "observations.json"),
                "--audit",
                str(audit_out / "audit-report.json"),
                "--facts",
                str(C1 / "facts-hat.json"),
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        report = load_json(out / "geo-prompt-log.json")
        facts = next(item for item in report["own_site_checks"] if item["kind"] == "facts_in_text")
        self.assertIn(facts["result"], {"fail", "needs_review"})
        self.assertNotEqual(facts["result"], "pass")
        neg_out = REPO / "artifacts" / "runs" / "c1-b10-negation"
        negation = run_cli(
            [
                "geo",
                "--mode",
                "fixture",
                "--geo-mode",
                "fixture",
                "--prompts",
                str(C1 / "geo" / "prompts.json"),
                "--observations",
                str(C1 / "geo" / "observations.json"),
                "--audit",
                str(audit_out / "audit-report.json"),
                "--facts",
                str(C1 / "facts-negation.json"),
                "--out",
                str(neg_out),
            ]
        )
        self.assertEqual(negation.returncode, 0, negation.stderr)
        neg_report = load_json(neg_out / "geo-prompt-log.json")
        neg_facts = next(item for item in neg_report["own_site_checks"] if item["kind"] == "facts_in_text")
        self.assertIn(neg_facts["result"], {"fail", "needs_review"})

        from seo_engine.geo import _page_url_for_html
        from seo_engine.html_parse import parse_html

        report_audit = load_json(audit_out / "audit-report.json")
        base = _page_url_for_html(about_html, report_audit, None)
        self.assertTrue(base.startswith("https://own.example.test/"))
        parsed = parse_html(about_html.read_text(encoding="utf-8"), "https://bengaluru-textiles.example.test/about")
        hrefs = {link["href"] for link in parsed.get("links") or []}
        self.assertIn("https://bengaluru-textiles.example.test/visit", hrefs)
        self.assertNotIn("https://own.example.test/visit", hrefs)

    def test_envelope_license_mentions_mit(self) -> None:
        cost = default_cost()
        self.assertIn("MIT", cost["software_license"])
        self.assertNotIn("Apache-2.0", cost["software_license"])
        out = REPO / "artifacts" / "runs" / "c1-license"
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
        self.assertEqual(result.returncode, 0, result.stderr)
        report = load_json(out / "audit-report.json")
        self.assertIn("MIT", report["cost"]["software_license"])

    def test_telemetry_rows_validate_and_omit_secrets(self) -> None:
        out = REPO / "artifacts" / "runs" / "c1-telemetry"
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
        self.assertEqual(result.returncode, 0, result.stderr)
        path = out / "telemetry.jsonl"
        self.assertTrue(path.is_file())
        count = validate_jsonl(path, "telemetry.schema.json")
        self.assertGreaterEqual(count, 1)
        rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
        self.assertTrue(any(row["duration_ms"] >= 0 for row in rows))
        blob = path.read_text(encoding="utf-8").lower()
        self.assertNotIn("<html", blob)
        self.assertNotIn("authorization", blob)
        self.assertNotIn("api_key", blob)
        self.assertTrue(all(row["tokens"] is None for row in rows))
        self.assertTrue(all(row["cost"] is None for row in rows))
        self.assertTrue(all(row["memory"]["scope"] for row in rows))
        self.assertTrue(all(isinstance(row["duration_ms"], (int, float)) and row["duration_ms"] >= 0 for row in rows))
        self.assertIn("fetch", {row["operation"] for row in rows})

        fixture_run = REPO / "artifacts" / "runs" / "c1-telemetry-fixture-run"
        fixture_result = run_cli(
            [
                "run",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(REPO / "fixtures"),
                "--out",
                str(fixture_run),
            ]
        )
        self.assertEqual(fixture_result.returncode, 0, fixture_result.stderr + fixture_result.stdout)
        fixture_path = fixture_run / "telemetry.jsonl"
        self.assertTrue(fixture_path.is_file())
        validate_jsonl(fixture_path, "telemetry.schema.json")
        fixture_rows = [
            json.loads(line) for line in fixture_path.read_text(encoding="utf-8").splitlines() if line.strip()
        ]
        operations = {row["operation"] for row in fixture_rows}
        for required in ("access", "fetch", "validate", "audit", "extract", "gap", "opportunities", "geo", "run"):
            self.assertIn(required, operations)
        self.assertTrue(all(isinstance(row["duration_ms"], (int, float)) and row["duration_ms"] >= 0 for row in fixture_rows))
        self.assertTrue(any(row["status"] == "partial" for row in fixture_rows))
        fetch_rows = [row for row in fixture_rows if row["operation"] == "fetch"]
        self.assertTrue(fetch_rows)
        self.assertTrue(any(row["status"] in {"ok", "partial"} for row in fetch_rows))

        denied = run_cli(
            [
                "fetch",
                "--mode",
                "live_public",
                "--urls",
                str(REPO / "fixtures" / "own-site" / "urls.txt"),
                "--out",
                str(REPO / "artifacts" / "runs" / "c1-telemetry-error"),
            ]
        )
        self.assertIn(denied.returncode, {2, 3})
        error_out = REPO / "artifacts" / "runs" / "c1-telemetry-error"
        error_path = error_out / "telemetry.jsonl"
        self.assertTrue(error_path.is_file())
        error_rows = [json.loads(line) for line in error_path.read_text(encoding="utf-8").splitlines() if line.strip()]
        self.assertTrue(any(row["status"] == "error" for row in error_rows))
        _assert_no_fixture_host_leak(self, denied, error_out)

    def test_gold_safety_live_outputs_exclude_fixture_hosts_on_refuse(self) -> None:
        out = REPO / "artifacts" / "runs" / "c1-gold-live"
        result = run_cli(
            [
                "extract",
                "--config",
                str(LIVE_CONFIG),
                "--mode",
                "live_public",
                "--approve-live-fetch",
                "--out",
                str(out),
            ]
        )
        self.assertIn(result.returncode, {2, 3}, result.stderr)
        _assert_no_fixture_host_leak(self, result, out)
        if (out / "extraction-record.json").is_file():
            self.assertFalse(_blob_has_fixture_host(load_json(out / "extraction-record.json")))


if __name__ == "__main__":
    unittest.main()
