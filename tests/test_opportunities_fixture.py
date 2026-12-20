import unittest

from tests.helpers import REPO, load_json, run_cli


class OpportunityFixtureTests(unittest.TestCase):
    def test_opportunities_cite_evidence(self) -> None:
        run_out = REPO / "artifacts" / "runs" / "test-opp-pipeline"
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
        report = load_json(run_out / "opportunities" / "opportunity-report.json")
        self.assertTrue(report["opportunities"])
        for item in report["opportunities"]:
            self.assertTrue(item["quality_checklist"])
            if item["status"] == "supported":
                self.assertTrue(item["evidence"])
            for link in item["internal_link_suggestions"]:
                self.assertEqual(link["review"], "human_review_required")
        blob = str(report).lower()
        self.assertNotIn("guaranteed ranking", blob)
        self.assertNotIn("magic word count of", blob)
        self.assertNotIn("write 1500 words", blob)


if __name__ == "__main__":
    unittest.main()
