import json
import unittest

from tests.helpers import REPO, load_json, run_cli

RESULTS = REPO / "reports" / "benchmark-results"
BENCH_OWN = REPO / "fixtures" / "benchmark" / "own-site"
BENCH_COMP = REPO / "fixtures" / "benchmark" / "competitors"


def _write_result(name: str, payload: dict) -> None:
    RESULTS.mkdir(parents=True, exist_ok=True)
    path = RESULTS / name
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


class A8BenchmarkTests(unittest.TestCase):
    def test_expected_metadata_and_links(self) -> None:
        out = REPO / "artifacts" / "runs" / "a8-bench-extract-own"
        result = run_cli(
            [
                "extract",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(REPO / "fixtures" / "own-site"),
                "--set-source",
                "fixture",
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        record = load_json(out / "extraction-record.json")
        home = next(page for page in record["pages"] if page["source_url"] == "https://own.example.test/")
        self.assertEqual(home["title"], "Example Own Site Home")
        self.assertEqual(home["meta_description"], "Public fixture homepage for the SEO engine own-site audit.")
        self.assertEqual(home["canonical"], "https://own.example.test/")
        hrefs = {link["href"] for link in home["links"]}
        kinds = {link["kind"] for link in home["links"]}
        self.assertIn("https://own.example.test/about", hrefs)
        self.assertIn("https://competitor.example.test/guide", hrefs)
        self.assertEqual(kinds, {"internal", "external"})
        for term in home["terms"]:
            self.assertEqual(term["data_class"], "extracted_page_term")
            self.assertNotIn("rank", term)
        _write_result(
            "metadata-links.json",
            {
                "classification": "mocked",
                "title": home["title"],
                "canonical": home["canonical"],
                "link_count": len(home["links"]),
                "term_classes": sorted({term["data_class"] for term in home["terms"]}),
            },
        )

    def test_canonical_redirect_error_and_false_positives(self) -> None:
        out = REPO / "artifacts" / "runs" / "a8-bench-audit"
        result = run_cli(
            [
                "audit",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(BENCH_OWN),
                "--urls",
                str(BENCH_OWN / "urls.txt"),
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        report = load_json(out / "audit-report.json")
        issues = {(item["issue_id"], item["url"]) for item in report["issues"]}
        self.assertIn(("html.canonical.missing", "https://bench.example.test/missing-canonical"), issues)
        self.assertIn(("html.status.error", "https://bench.example.test/gone"), issues)
        self.assertIn(("html.redirect.chain", "https://bench.example.test/old-home"), issues)
        self.assertIn(("html.robots.disallow", "https://bench.example.test/private"), issues)
        self.assertIn(("html.fetch.failed", "https://bench.example.test/does-not-exist"), issues)
        home_issues = {issue_id for issue_id, url in issues if url == "https://bench.example.test/"}
        for unexpected in [
            "html.title.missing",
            "html.description.missing",
            "html.h1.missing",
            "html.canonical.missing",
            "html.canonical.mismatch",
        ]:
            self.assertNotIn(unexpected, home_issues)
        slash_issues = {
            issue_id for issue_id, url in issues if url == "https://bench.example.test/slash-canonical"
        }
        self.assertNotIn("html.canonical.mismatch", slash_issues)
        duplicate_page = next(
            page for page in report["pages"] if page["url"] == "https://bench.example.test/duplicate-canonical"
        )
        duplicate_issue_ids = {
            issue_id for issue_id, url in issues if url == "https://bench.example.test/duplicate-canonical"
        }
        _write_result(
            "canonical-redirect-error.json",
            {
                "classification": "mocked",
                "issue_ids": sorted({item["issue_id"] for item in report["issues"]}),
                "duplicate_canonical_kept": duplicate_page["canonical"],
                "duplicate_canonical_issue_emitted": "html.canonical.duplicate" in duplicate_issue_ids
                or "html.canonical.multiple" in duplicate_issue_ids,
                "home_false_positive_issues": sorted(home_issues),
                "slash_canonical_mismatch": "html.canonical.mismatch" in slash_issues,
            },
        )

    def test_competitor_overlap_and_missing_terms(self) -> None:
        extract_out = REPO / "artifacts" / "runs" / "a8-bench-gap-extract"
        own = run_cli(
            [
                "extract",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(BENCH_OWN),
                "--urls",
                str(BENCH_OWN / "urls.txt"),
                "--set-source",
                "fixture",
                "--out",
                str(extract_out / "own"),
            ]
        )
        self.assertEqual(own.returncode, 0, own.stderr + own.stdout)
        competitors = run_cli(
            [
                "extract",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(BENCH_COMP),
                "--urls",
                str(BENCH_COMP / "urls.txt"),
                "--out",
                str(extract_out / "competitors"),
            ]
        )
        self.assertEqual(competitors.returncode, 0, competitors.stderr + competitors.stdout)
        gap_out = REPO / "artifacts" / "runs" / "a8-bench-gap"
        result = run_cli(
            [
                "gap",
                "--own",
                str(extract_out / "own" / "extraction-record.json"),
                "--competitors",
                str(extract_out / "competitors" / "extraction-record.json"),
                "--seeds",
                str(REPO / "fixtures" / "seeds.txt"),
                "--out",
                str(gap_out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        report = load_json(gap_out / "gap-report.json")
        kinds = {row["gap_kind"] for row in report["rows"]}
        phrases = {(row["gap_kind"], row["phrase"]) for row in report["rows"]}
        self.assertIn("shared_term", kinds)
        self.assertIn("competitor_only_term", kinds)
        self.assertTrue(any(kind == "shared_term" and "benchmark home" in phrase for kind, phrase in phrases))
        self.assertTrue(
            any(kind == "competitor_only_term" and "apartment pickup" in phrase for kind, phrase in phrases)
        )
        self.assertFalse(report["columns"]["provider_rank_or_volume"]["present"])
        self.assertIsNone(report["columns"]["provider_rank_or_volume"]["item_count"])
        self.assertFalse(report["columns"]["gsc_query_row"]["present"])
        self.assertIsNone(report["columns"]["gsc_query_row"]["item_count"])
        for row in report["rows"]:
            self.assertIsNone(row["volume"])
            self.assertIsNone(row["rank"])
            self.assertIsNone(row["difficulty"])
            classes = {source["data_class"] for source in row["sources"]}
            self.assertNotIn("provider_rank_or_volume", classes)
        own_record = load_json(extract_out / "own" / "extraction-record.json")
        extracted = [
            term["text"]
            for page in own_record["pages"]
            for term in page.get("terms") or []
        ]
        _write_result(
            "competitor-gap.json",
            {
                "classification": "mocked",
                "shared_term_count": sum(1 for row in report["rows"] if row["gap_kind"] == "shared_term"),
                "competitor_only_count": sum(
                    1 for row in report["rows"] if row["gap_kind"] == "competitor_only_term"
                ),
                "provider_rank_or_volume_present": report["columns"]["provider_rank_or_volume"]["present"],
                "gsc_query_row_present": report["columns"]["gsc_query_row"]["present"],
                "extracted_term_sample": extracted[:12],
                "note": "Extracted terms are extracted_page_term rows, not verified rankings.",
            },
        )

    def test_absent_provider_data_stays_unavailable(self) -> None:
        out = REPO / "artifacts" / "runs" / "a8-bench-access"
        result = run_cli(
            [
                "access",
                "--config",
                str(REPO / "fixtures" / "benchmark" / "seo-engine.no-gsc.json"),
                "--mode",
                "fixture",
                "--fixture-dir",
                str(REPO / "fixtures" / "benchmark"),
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        report = load_json(out / "access-register.json")
        states = {item["source_name"]: item["authorization_state"] for item in report["sources"]}
        self.assertEqual(states["paid_rank"], "unavailable")
        self.assertEqual(states["paid_backlinks"], "unavailable")
        self.assertEqual(states["geo_collector"], "unavailable")
        self.assertEqual(report.get("gsc_query_rows") or [], [])
        blob = json.dumps(report)
        self.assertNotIn('"position": 0', blob)
        _write_result(
            "absent-provider.json",
            {
                "classification": "mocked",
                "authorization_states": states,
                "gsc_query_rows": report.get("gsc_query_rows") or [],
            },
        )

    def test_malformed_inputs_and_failure_handling(self) -> None:
        bad_config = run_cli(
            [
                "fetch",
                "--config",
                str(REPO / "fixtures" / "malformed-config.json"),
                "--out",
                str(REPO / "artifacts" / "runs" / "a8-bench-bad-config"),
            ]
        )
        self.assertEqual(bad_config.returncode, 2, bad_config.stderr)
        malformed_url = run_cli(
            [
                "fetch",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(BENCH_OWN),
                "--urls",
                str(REPO / "fixtures" / "benchmark" / "malformed-urls.txt"),
                "--out",
                str(REPO / "artifacts" / "runs" / "a8-bench-bad-url"),
            ]
        )
        self.assertIn(malformed_url.returncode, {2, 3}, malformed_url.stderr)
        missing_gap = run_cli(
            [
                "gap",
                "--own",
                str(REPO / "fixtures" / "benchmark" / "empty-extract.json"),
                "--competitors",
                str(REPO / "artifacts" / "runs" / "missing-gap-competitors.json"),
                "--out",
                str(REPO / "artifacts" / "runs" / "a8-bench-missing-gap"),
            ]
        )
        self.assertEqual(missing_gap.returncode, 2, missing_gap.stderr)
        live_denied = run_cli(
            [
                "audit",
                "--mode",
                "live_public",
                "--urls",
                str(REPO / "fixtures" / "own-site" / "urls.txt"),
                "--out",
                str(REPO / "artifacts" / "runs" / "a8-bench-live-denied"),
            ]
        )
        self.assertEqual(live_denied.returncode, 3, live_denied.stderr)
        _write_result(
            "malformed-failure.json",
            {
                "classification": "mocked",
                "malformed_config_exit": bad_config.returncode,
                "malformed_url_exit": malformed_url.returncode,
                "missing_gap_input_exit": missing_gap.returncode,
                "live_without_approval_exit": live_denied.returncode,
            },
        )

    def test_malformed_html_does_not_crash_extract(self) -> None:
        urls = REPO / "artifacts" / "runs" / "a8-malformed-urls.txt"
        urls.parent.mkdir(parents=True, exist_ok=True)
        urls.write_text("https://bench.example.test/malformed\n", encoding="utf-8")
        out = REPO / "artifacts" / "runs" / "a8-bench-malformed-html"
        result = run_cli(
            [
                "extract",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(BENCH_OWN),
                "--urls",
                str(urls),
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        record = load_json(out / "extraction-record.json")
        page = record["pages"][0]
        self.assertIn(page["fetch_status"], {"ok", "malformed"})
        self.assertTrue(page.get("main_text") or page.get("extract_pointer") or page.get("title"))
        _write_result(
            "malformed-html.json",
            {
                "classification": "mocked",
                "fetch_status": page["fetch_status"],
                "title": page.get("title"),
                "main_text_chars": len(page.get("main_text") or ""),
            },
        )

    def test_repeatability_of_contract_fields(self) -> None:
        first = REPO / "artifacts" / "runs" / "a8-bench-repeat-1"
        second = REPO / "artifacts" / "runs" / "a8-bench-repeat-2"
        for out in (first, second):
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
        left = load_json(first / "audit-report.json")
        right = load_json(second / "audit-report.json")
        left_ids = sorted({item["issue_id"] for item in left["issues"]})
        right_ids = sorted({item["issue_id"] for item in right["issues"]})
        self.assertEqual(left_ids, right_ids)
        self.assertEqual(
            sorted({item["field"] for item in left["unavailable"]}),
            sorted({item["field"] for item in right["unavailable"]}),
        )
        _write_result(
            "repeatability.json",
            {
                "classification": "mocked",
                "issue_ids": left_ids,
                "unavailable_fields": sorted({item["field"] for item in left["unavailable"]}),
            },
        )


if __name__ == "__main__":
    unittest.main()
