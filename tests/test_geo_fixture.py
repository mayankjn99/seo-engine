import unittest

from tests.helpers import REPO, load_json, run_cli


class GeoFixtureTests(unittest.TestCase):
    def test_geo_fixture_separates_observations_and_estimates(self) -> None:
        audit_out = REPO / "artifacts" / "runs" / "test-geo-audit"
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
        out = REPO / "artifacts" / "runs" / "test-geo"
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
                "--estimates",
                str(REPO / "fixtures" / "geo" / "estimates.json"),
                "--audit",
                str(audit_out / "audit-report.json"),
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        report = load_json(out / "geo-prompt-log.json")
        unavailable = {item["field"] for item in report["unavailable"]}
        self.assertIn("geo_collector", unavailable)
        for row in report["observations"]:
            self.assertEqual(row["data_class"], "geo_observation")
            self.assertTrue(row["provider"])
            self.assertTrue(row["observed_at"])
            self.assertIn("mention", row)
            self.assertIn("citation", row)
        for row in report["estimates"]:
            self.assertEqual(row["data_class"], "geo_estimate")
        details = " ".join(item.get("detail") or "" for item in report["unavailable"]).lower()
        self.assertIn("not a geo result", details)
        for row in report["observations"]:
            self.assertNotEqual(row.get("factual_notes", "").lower(), "geo result")

    def test_authorized_provider_refused(self) -> None:
        result = run_cli(
            [
                "geo",
                "--mode",
                "fixture",
                "--geo-mode",
                "authorized_provider",
                "--out",
                str(REPO / "artifacts" / "runs" / "test-geo-refuse"),
            ]
        )
        self.assertEqual(result.returncode, 3, result.stderr)


if __name__ == "__main__":
    unittest.main()
