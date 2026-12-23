import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class InferenceCliTest(unittest.TestCase):
    def test_offline_packet_resume_and_fallback(self):
        task = {"task_id": "example", "task_type": "content_brief", "prompt_version": "1", "question": "What is known?", "evidence": [{"id": "e1", "text": "A sample fact.", "source": "https://example.com/sample", "retrieved_at": "2026-12-21"}]}
        result = {"task_id": "example", "status": "partial", "claims": [{"text": "A sample fact.", "citations": ["e1"]}]}
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            task_path, result_path = root / "task.json", root / "answer.json"
            task_path.write_text(json.dumps(task))
            result_path.write_text(json.dumps(result))
            def run(*args):
                return subprocess.run([sys.executable, "-m", "seo_engine", "inference", *args], capture_output=True, text=True)
            fallback = run("fallback", "--input", str(task_path))
            self.assertEqual(fallback.returncode, 4, fallback.stderr)
            self.assertEqual(json.loads(fallback.stdout)["status"], "partial")
            os.environ["SEO_TEST_MOCK_KEY"] = "test-secret"
            self.addCleanup(os.environ.pop, "SEO_TEST_MOCK_KEY", None)
            mock = run("mock-byok", "--input", str(task_path), "--mock-response", str(result_path), "--key-env", "SEO_TEST_MOCK_KEY", "--approve-mock")
            self.assertEqual(mock.returncode, 0, mock.stderr)
            finalized = json.loads(mock.stdout)
            self.assertTrue(finalized["review_required"])
            self.assertEqual(finalized["support_status"], "unverified")
            self.assertTrue(finalized["claims"][0]["review_required"])
            self.assertEqual(finalized["claims"][0]["support_status"], "unverified")
            self.assertNotIn("test-secret", mock.stdout + mock.stderr)
            packet = root / "packet"
            self.assertEqual(run("packet", "--input", str(task_path), "--packet-dir", str(packet)).returncode, 0)
            self.assertTrue((packet / "prompt.json").is_file())
            args = ("resume", "--input", str(result_path), "--packet-dir", str(packet))
            resumed = run(*args)
            self.assertEqual(resumed.returncode, 0, resumed.stderr)
            self.assertTrue(json.loads(resumed.stdout)["review_required"])
            self.assertEqual(json.loads(resumed.stdout)["claims"][0]["support_status"], "unverified")
            self.assertEqual(run(*args).returncode, 0)
            result["claims"][0]["citations"] = ["unknown"]
            result_path.write_text(json.dumps(result))
            self.assertEqual(run(*args).returncode, 2)
            self.assertEqual(json.loads((packet / "result.json").read_text())["claims"][0]["citations"], ["e1"])


if __name__ == "__main__":
    unittest.main()
