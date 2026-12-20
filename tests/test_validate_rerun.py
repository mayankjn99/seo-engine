import unittest

from tests.helpers import REPO, load_json, run_cli


class ValidateRerunTests(unittest.TestCase):
    def test_fixture_rerun_stable_contract_fields(self) -> None:
        out = REPO / "artifacts" / "runs" / "test-validate"
        result = run_cli(
            [
                "validate",
                "--fixture-dir",
                str(REPO / "fixtures"),
                "--out",
                str(out),
            ]
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        record = load_json(out / "validation-record.json")
        self.assertEqual(record["artifact_type"], "validation_record")
        rerun = next(item for item in record["checks"] if item["check_id"] == "fixture-rerun-stable")
        self.assertEqual(rerun["result"], "pass")
        live = next(item for item in record["checks"] if item["check_id"] == "live-smoke")
        self.assertEqual(live["classification"], "untested")
        first = load_json(out / "rerun-1" / "audit" / "audit-report.json")
        second = load_json(out / "rerun-2" / "audit" / "audit-report.json")
        self.assertEqual(
            sorted({item["field"] for item in first["unavailable"]}),
            sorted({item["field"] for item in second["unavailable"]}),
        )


if __name__ == "__main__":
    unittest.main()
