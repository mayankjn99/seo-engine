import unittest
from pathlib import Path

from seo_engine.config import load_config
from seo_engine.errors import ConfigError
from tests.helpers import REPO, run_cli


class ConfigTests(unittest.TestCase):
    def test_example_config_loads(self) -> None:
        config = load_config(REPO / "config" / "seo-engine.example.json")
        self.assertEqual(config["execution_mode"], "fixture")
        self.assertTrue(config["respect_robots"])
        self.assertFalse(config["allow_private_networks"])
        self.assertFalse(config["term_extraction"]["keyllm_enabled"])

    def test_respect_robots_false_rejected(self) -> None:
        with self.assertRaises(ConfigError):
            load_config(REPO / "fixtures" / "malformed-config.json")

    def test_malformed_config_cli(self) -> None:
        result = run_cli(["fetch", "--config", str(REPO / "fixtures" / "malformed-config.json"), "--out", str(REPO / "artifacts" / "runs" / "bad-config")])
        self.assertEqual(result.returncode, 2)
        self.assertIn("respect_robots", result.stderr)


if __name__ == "__main__":
    unittest.main()
