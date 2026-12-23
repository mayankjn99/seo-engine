import json
import tempfile
import unittest
from pathlib import Path
from seo_engine.cli import main


class ProductPipelineTest(unittest.TestCase):
    def test_fixture_sectors_and_resume(self):
        task = {'task_id': 'test', 'task_type': 'geo_answer', 'prompt_version': '1',
                'question': 'What is known?', 'evidence': []}
        result = {'task_id': 'test', 'status': 'partial', 'claims': []}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            task_path = root / 'task.json'
            result_path = root / 'result.json'
            task_path.write_text(json.dumps(task))
            result_path.write_text(json.dumps(result))
            for sector in ('bakery', 'textile'):
                out = root / sector
                code = main(['analyze', '--fixture-dir', f'fixtures/c2/{sector}', '--out', str(out), '--inference-task', str(task_path)])
                self.assertEqual(code, 4)
                self.assertTrue((out / 'actions.json').is_file())
                self.assertTrue((out / 'content-plan.json').is_file())
                self.assertEqual(main(['analyze', '--out', str(out), '--resume', str(result_path)]), 0)
                self.assertEqual(main(['analyze', '--out', str(out), '--resume', str(result_path)]), 0)
                manifest = json.loads((out / 'manifest.json').read_text())
                self.assertEqual(manifest['stages']['inference'], 'partial_no_claims')
                self.assertIn('Validated result', (out / 'report.md').read_text())
            self.assertNotIn('Clean dry household textiles', (root / 'bakery' / 'content-plan.json').read_text())
