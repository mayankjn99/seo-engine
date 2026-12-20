import unittest

from tests.helpers import run_cli


class CliHelpTests(unittest.TestCase):
    def test_help_lists_commands(self) -> None:
        result = run_cli(["--help"])
        self.assertEqual(result.returncode, 0, result.stderr)
        for command in [
            "fetch",
            "extract",
            "audit",
            "gap",
            "opportunities",
            "access",
            "geo",
            "validate",
            "run",
        ]:
            self.assertIn(command, result.stdout)


if __name__ == "__main__":
    unittest.main()
