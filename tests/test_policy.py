import unittest

from seo_engine.errors import PolicyRefusal
from seo_engine.policy import parse_public_url, require_live_approval
from tests.helpers import REPO, run_cli


class PolicyTests(unittest.TestCase):
    def test_loopback_refused(self) -> None:
        with self.assertRaises(PolicyRefusal):
            parse_public_url("http://127.0.0.1/")

    def test_live_without_approval_refused(self) -> None:
        with self.assertRaises(PolicyRefusal):
            require_live_approval("live_public", False, {"approvals": {"live_public_fetch": False}})

    def test_cli_loopback_exit_3(self) -> None:
        urls = REPO / "artifacts" / "runs" / "loopback-urls.txt"
        urls.parent.mkdir(parents=True, exist_ok=True)
        urls.write_text("http://127.0.0.1/\n", encoding="utf-8")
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
                str(REPO / "artifacts" / "runs" / "loopback"),
            ]
        )
        self.assertEqual(result.returncode, 3, result.stderr)

    def test_live_fetch_without_approval_exit_3(self) -> None:
        result = run_cli(
            [
                "fetch",
                "--mode",
                "live_public",
                "--urls",
                str(REPO / "fixtures" / "own-site" / "urls.txt"),
                "--out",
                str(REPO / "artifacts" / "runs" / "live-denied"),
            ]
        )
        self.assertEqual(result.returncode, 3, result.stderr)


if __name__ == "__main__":
    unittest.main()
