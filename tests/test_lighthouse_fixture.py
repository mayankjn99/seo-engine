import unittest

from seo_engine.lighthouse import load_fixture_metrics, lighthouse_available
from tests.helpers import REPO, load_json, run_cli


class LighthouseFixtureTests(unittest.TestCase):
    def test_fixture_json_normalizes_lab_metrics(self) -> None:
        payload = load_json(REPO / "fixtures" / "own-site" / "lighthouse-mobile.json")
        metric = load_fixture_metrics(payload)
        self.assertEqual(metric["data_class"], "lab_metric")
        self.assertEqual(metric["lcp_ms"], 2140.0)
        self.assertEqual(metric["inp_ms"], 168.0)
        self.assertEqual(metric["cls"], 0.03)
        self.assertEqual(metric["form_factor"], "mobile")

    def test_audit_lists_field_cwv_unavailable(self) -> None:
        out = REPO / "artifacts" / "runs" / "test-lighthouse"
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
        unavailable = {item["field"] for item in report["unavailable"]}
        self.assertIn("field_cwv", unavailable)
        self.assertTrue(report["lab_metrics"])
        self.assertEqual(report["lab_metrics"][0]["data_class"], "lab_metric")

    def test_live_lighthouse_availability_is_honest(self) -> None:
        # Live Lighthouse is untested in A7. The adapter must not invent metrics.
        self.assertIsInstance(lighthouse_available(), bool)


if __name__ == "__main__":
    unittest.main()
