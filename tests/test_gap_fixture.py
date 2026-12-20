import unittest

from tests.helpers import REPO, load_json, run_cli


class GapFixtureTests(unittest.TestCase):
    def test_gap_keeps_source_columns_separate(self) -> None:
        extract_out = REPO / "artifacts" / "runs" / "test-gap-extract"
        own = run_cli(
            [
                "extract",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(REPO / "fixtures" / "own-site"),
                "--set-source",
                "fixture",
                "--out",
                str(extract_out / "own"),
            ]
        )
        self.assertEqual(own.returncode, 0, own.stderr)
        competitors = run_cli(
            [
                "extract",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(REPO / "fixtures" / "competitors"),
                "--out",
                str(extract_out / "competitors"),
            ]
        )
        self.assertEqual(competitors.returncode, 0, competitors.stderr)
        gap_out = REPO / "artifacts" / "runs" / "test-gap"
        result = run_cli(
            [
                "gap",
                "--own",
                str(extract_out / "own" / "extraction-record.json"),
                "--competitors",
                str(extract_out / "competitors" / "extraction-record.json"),
                "--seeds",
                str(REPO / "fixtures" / "seeds.txt"),
                "--gsc",
                str(REPO / "fixtures" / "gsc-export.json"),
                "--out",
                str(gap_out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        report = load_json(gap_out / "gap-report.json")
        columns = report["columns"]
        for name in [
            "extracted_page_term",
            "sitemap_topic",
            "operator_seed_hypothesis",
            "gsc_query_row",
            "provider_rank_or_volume",
        ]:
            self.assertIn(name, columns)
        self.assertFalse(columns["provider_rank_or_volume"]["present"])
        self.assertIsNone(columns["provider_rank_or_volume"]["item_count"])
        seed_rows = [row for row in report["rows"] if row["gap_kind"] == "seed_without_page"]
        for row in report["rows"]:
            self.assertIsNone(row["volume"])
            self.assertIsNone(row["rank"])
            self.assertIsNone(row["difficulty"])
            classes = {source["data_class"] for source in row["sources"]}
            self.assertNotIn("provider_rank_or_volume", classes)
        if seed_rows:
            self.assertEqual(seed_rows[0]["sources"][0]["data_class"], "operator_seed_hypothesis")


if __name__ == "__main__":
    unittest.main()
