import unittest

from tests.helpers import REPO, load_json, run_cli


class AccessFixtureTests(unittest.TestCase):
    def test_access_register_and_fixture_gsc(self) -> None:
        out = REPO / "artifacts" / "runs" / "test-access"
        result = run_cli(
            [
                "access",
                "--mode",
                "fixture",
                "--gsc-export",
                str(REPO / "fixtures" / "gsc-export.json"),
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        report = load_json(out / "access-register.json")
        names = {item["source_name"] for item in report["sources"]}
        for required in [
            "google_search_console",
            "ga4",
            "google_business_profile",
            "paid_rank",
            "paid_backlinks",
            "geo_collector",
        ]:
            self.assertIn(required, names)
        self.assertTrue(report["gsc_query_rows"])
        for row in report["gsc_query_rows"]:
            self.assertEqual(row["data_class"], "gsc_query_row")
            self.assertTrue(row["fixture"])
            self.assertNotEqual(row["data_class"], "extracted_page_term")
        missing = next(row for row in report["gsc_query_rows"] if row["query"] == "fixture missing position")
        self.assertIsNone(missing["position"])

    def test_paid_provider_refusal(self) -> None:
        result = run_cli(
            [
                "access",
                "--mode",
                "fixture",
                "--approve-paid",
                "--out",
                str(REPO / "artifacts" / "runs" / "test-paid-refuse"),
            ]
        )
        self.assertEqual(result.returncode, 3, result.stderr)


if __name__ == "__main__":
    unittest.main()
