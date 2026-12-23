import unittest

from tests.helpers import REPO, load_json, run_cli


class A8RepairTests(unittest.TestCase):
    def test_run_invokes_validate(self) -> None:
        out = REPO / "artifacts" / "runs" / "test-a8-run-validate"
        result = run_cli(
            [
                "run",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(REPO / "fixtures"),
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        record_path = out / "validation-record.json"
        self.assertTrue(record_path.is_file(), "run must write validation-record.json")
        record = load_json(record_path)
        self.assertEqual(record["artifact_type"], "validation_record")
        rerun = next(item for item in record["checks"] if item["check_id"] == "fixture-rerun-stable")
        self.assertEqual(rerun["result"], "pass")
        live = next(item for item in record["checks"] if item["check_id"] == "live-smoke")
        self.assertEqual(live["classification"], "untested")

    def test_geo_facts_in_text_matches_page_text(self) -> None:
        run_out = REPO / "artifacts" / "runs" / "test-a8-geo-facts"
        pipeline = run_cli(
            [
                "run",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(REPO / "fixtures"),
                "--out",
                str(run_out),
            ]
        )
        self.assertEqual(pipeline.returncode, 0, pipeline.stderr + pipeline.stdout)
        report = load_json(run_out / "geo" / "geo-prompt-log.json")
        facts = next(item for item in report["own_site_checks"] if item["kind"] == "facts_in_text")
        self.assertEqual(facts["result"], "needs_review")
        self.assertIn("Fact match is unclear and needs review", facts["detail"])
        self.assertNotIn("Fact file present", facts["detail"])

    def test_geo_facts_in_text_fails_when_absent_from_page(self) -> None:
        audit_out = REPO / "artifacts" / "runs" / "test-a8-geo-mismatch-audit"
        audit = run_cli(
            [
                "audit",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(REPO / "fixtures" / "own-site"),
                "--out",
                str(audit_out),
            ]
        )
        self.assertEqual(audit.returncode, 0, audit.stderr)
        out = REPO / "artifacts" / "runs" / "test-a8-geo-mismatch"
        result = run_cli(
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
                "--audit",
                str(audit_out / "audit-report.json"),
                "--facts",
                str(REPO / "fixtures" / "facts-mismatch.json"),
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        report = load_json(out / "geo-prompt-log.json")
        facts = next(item for item in report["own_site_checks"] if item["kind"] == "facts_in_text")
        self.assertEqual(facts["result"], "fail")
        self.assertIn("solar panel recycling", facts["detail"])

    def test_robots_skipped_page_does_not_invent_extract(self) -> None:
        out = REPO / "artifacts" / "runs" / "test-a8-skip-extract"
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
        private = next(page for page in record["pages"] if page["source_url"].endswith("/private"))
        self.assertEqual(private["fetch_status"], "skipped_robots")
        self.assertEqual(private["robots_status"], "disallowed")
        self.assertIsNone(private["title"])
        self.assertEqual(private["main_text"], "")
        self.assertFalse(private.get("extract_pointer"))
        self.assertNotIn("must not be fetched", private.get("main_text") or "")
        self.assertEqual(private["terms"], [])


if __name__ == "__main__":
    unittest.main()
