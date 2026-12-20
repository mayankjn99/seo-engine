import unittest

from tests.helpers import REPO, load_json, run_cli


class AuditFixtureTests(unittest.TestCase):
    def test_own_site_audit_unavailable_metrics(self) -> None:
        out = REPO / "artifacts" / "runs" / "test-audit"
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
        self.assertTrue(report["issues"])
        issue = report["issues"][0]
        self.assertTrue(issue["issue_id"])
        self.assertTrue(issue["url"])
        self.assertTrue(issue["collected_at"])
        unavailable = {item["field"] for item in report["unavailable"]}
        for field in ["field_cwv", "schema_validation", "url_inspection", "index_census"]:
            self.assertIn(field, unavailable)
        for metric in report["lab_metrics"]:
            self.assertEqual(metric["data_class"], "lab_metric")
            self.assertNotEqual(metric["data_class"], "field_metric")
        for extract in report["structured_data"]:
            self.assertEqual(extract["data_class"], "extracted_structured_data")
            self.assertEqual(extract["validation_status"], "not_validated")
        blob = str(report)
        self.assertNotIn('"field_cwv": 0', blob)
        self.assertNotIn('"schema_validation": 0', blob)


if __name__ == "__main__":
    unittest.main()
