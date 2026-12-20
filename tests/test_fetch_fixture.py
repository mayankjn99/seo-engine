import unittest
from pathlib import Path

from tests.helpers import REPO, load_json, run_cli


class FetchFixtureTests(unittest.TestCase):
    def test_fixture_fetch_writes_record(self) -> None:
        out = REPO / "artifacts" / "runs" / "test-fetch"
        result = run_cli(
            [
                "fetch",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(REPO / "fixtures" / "own-site"),
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        record = load_json(out / "fetch-record.json")
        self.assertEqual(record["artifact_type"], "fetch_record")
        fetched = [row for row in record["fetches"] if row.get("html_cache_path")]
        self.assertTrue(fetched)
        row = fetched[0]
        self.assertIn("url", row)
        self.assertIn("retrieved_at", row)
        self.assertEqual(row["robots_status"], "fixture")
        self.assertIs(row["cache_hit"], False)

    def test_robots_disallow_skips_url(self) -> None:
        out = REPO / "artifacts" / "runs" / "test-fetch-robots"
        result = run_cli(
            [
                "fetch",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(REPO / "fixtures" / "own-site"),
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        record = load_json(out / "fetch-record.json")
        private = next(row for row in record["fetches"] if row["url"].endswith("/private"))
        self.assertEqual(private["robots_status"], "disallowed")
        self.assertEqual(private["error"], "robots_disallow")
        self.assertGreaterEqual(record["coverage"]["urls_skipped_robots"], 1)

    def test_missing_fixture_marks_failed(self) -> None:
        urls = REPO / "artifacts" / "runs" / "missing-urls.txt"
        urls.parent.mkdir(parents=True, exist_ok=True)
        urls.write_text("https://own.example.test/does-not-exist\n", encoding="utf-8")
        out = REPO / "artifacts" / "runs" / "test-missing-fixture"
        result = run_cli(
            [
                "fetch",
                "--mode",
                "fixture",
                "--fixture-dir",
                str(REPO / "fixtures" / "own-site"),
                "--urls",
                str(urls),
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        record = load_json(out / "fetch-record.json")
        self.assertEqual(record["fetches"][0]["error"], "missing_fixture")
        self.assertEqual(record["coverage"]["urls_failed"], 1)


if __name__ == "__main__":
    unittest.main()
