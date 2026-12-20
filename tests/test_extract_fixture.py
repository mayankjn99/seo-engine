import unittest

from tests.helpers import REPO, load_json, run_cli


class ExtractFixtureTests(unittest.TestCase):
    def test_competitor_extraction_record(self) -> None:
        out = REPO / "artifacts" / "runs" / "test-extract"
        result = run_cli(
            [
                "extract",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(REPO / "fixtures" / "competitors"),
                "--urls",
                str(REPO / "fixtures" / "competitors" / "urls.txt"),
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        record = load_json(out / "extraction-record.json")
        self.assertEqual(record["competitor_set_source"], "fixture")
        page = record["pages"][0]
        self.assertTrue(page["source_url"])
        self.assertTrue(page["retrieved_at"])
        self.assertTrue(page["headings"])
        self.assertTrue(page.get("main_text") or page.get("extract_pointer"))
        self.assertTrue(page["links"])
        for term in page["terms"]:
            self.assertEqual(term["data_class"], "extracted_page_term")
            self.assertNotIn("rank", term)
            self.assertNotIn("difficulty", term)
            self.assertNotEqual(term.get("data_class"), "gsc_query_row")


if __name__ == "__main__":
    unittest.main()
