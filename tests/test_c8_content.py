import json
import unittest
from pathlib import Path
from seo_engine.actions import build_actions
from seo_engine.content_plan import build_content_plan

class ContentTest(unittest.TestCase):
    def setUp(self):
        self.opp = {'opportunities': [{'opportunity_id': 'o1', 'status': 'supported', 'title': 'Review', 'proposed_target': {'kind': 'refresh'}, 'evidence': [{'kind': 'audit_issue', 'id': 'a1'}]}, {'status': 'unavailable', 'evidence': []}]}

    def test_actions_and_missing_facts(self):
        actions = build_actions(self.opp)
        self.assertEqual(len(actions['actions']), 1)
        self.assertEqual([m['day'] for m in actions['measurement_plan']], [7, 30, 60, 90])
        self.assertIsNone(build_content_plan(self.opp)['draft'])

    def test_textile_evidence_and_draft(self):
        facts = json.loads(Path('fixtures/c8/textile/facts.json').read_text())['facts']
        plan = build_content_plan(self.opp, facts)
        self.assertGreaterEqual(len(plan['briefs']), 5)
        draft = plan['draft']
        self.assertEqual(draft['status'], 'needs_human_review')
        for section in draft['paragraphs']:
            for claim in section['claims']:
                self.assertIn(claim['fact_id'], {f['id'] for f in facts})
                self.assertTrue(claim['source_url'].startswith('https://'))

    def test_bakery_no_textile_contamination(self):
        facts = [{'id': 'b1', 'text': 'The bakery is based in Mysuru.', 'source_url': 'https://mysuru-bakery.example.test/', 'topics': ['Visiting the bakery']}]
        plan = build_content_plan(self.opp, facts)
        self.assertNotIn('textile', str(plan).lower())
        self.assertIn('Mysuru', str(plan))
