import json
import tempfile
import unittest
from pathlib import Path

from seo_engine.geo import build_geo_log, classify_fact_match, _page_url_for_html
from seo_engine.errors import ConfigError


class GeoEvidenceTests(unittest.TestCase):
    def test_manual_claims_require_answer_evidence(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            prompts = root / 'prompts.json'
            observations = root / 'observations.json'
            prompts.write_text(json.dumps({'prompts': [{'prompt_id': 'p', 'text': 'Question?', 'region': 'test', 'intent': 'discovery'}]}))
            observations.write_text(json.dumps({'observations': [
                {'observation_id': 'a', 'prompt_id': 'p', 'provider': 'manual', 'observed_at': '2026-01-01T00:00:00Z', 'mention': True, 'citation': True, 'cited_urls': ['https://example.test']},
                {'observation_id': 'b', 'prompt_id': 'p', 'provider': 'manual', 'model': 'test-model', 'source': 'operator', 'observed_at': '2026-01-01T00:00:00Z', 'brand': 'Example', 'answer': 'Example cites https://example.test', 'cited_urls': ['https://example.test', 'https://unsupported.test']},
            ]}))
            result = build_geo_log(geo_mode='manual', prompts_path=prompts, observations_path=observations, estimates_path=None, audit=None, facts_path=None, out_dir=root, run_id='test', execution_mode='live_public')
            first, second = result['observations']
            self.assertIsNone(first['mention'])
            self.assertIsNone(first['citation'])
            self.assertEqual(first['cited_urls'], [])
            self.assertTrue(second['mention'])
            self.assertEqual(second['cited_urls'], ['https://example.test'])
            self.assertEqual(result['evidence_tag'], 'unavailable')
            self.assertEqual(result['prompts'][0]['region'], 'test')
            result = build_geo_log(geo_mode='manual', prompts_path=prompts, observations_path=observations, estimates_path=None, audit=None, facts_path=None, out_dir=root, run_id='test', execution_mode='fixture')
            self.assertEqual(result['evidence_tag'], 'unavailable')

    def test_citation_url_must_be_complete_token(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            prompts, observations = root / 'p.json', root / 'o.json'
            prompts.write_text(json.dumps({'prompts': [{'prompt_id': 'p', 'text': 'Question?'}]}))
            observations.write_text(json.dumps({'observations': [{'observation_id': 'o', 'prompt_id': 'p', 'provider': 'manual', 'observed_at': '2026-01-01T00:00:00Z', 'answer': 'See https://evil.test/redirect/https://example.test', 'cited_urls': ['https://example.test']}]}))
            row = build_geo_log(geo_mode='manual', prompts_path=prompts, observations_path=observations, estimates_path=None, audit=None, facts_path=None, out_dir=root, run_id='test', execution_mode='fixture')['observations'][0]
            self.assertEqual(row['cited_urls'], [])
            self.assertFalse(row['citation'])

    def test_empty_imports_and_malformed_shapes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            prompts, observations = root / 'p.json', root / 'o.json'
            def run():
                return build_geo_log(geo_mode='manual', prompts_path=prompts, observations_path=observations, estimates_path=None, audit=None, facts_path=None, out_dir=root, run_id='test', execution_mode='fixture')
            prompts.write_text(json.dumps({'prompts': [{'prompt_id': 'p', 'text': 'Question?'}]}))
            observations.write_text(json.dumps({'observations': []}))
            report = run()
            self.assertEqual(report['observations'], [])
            self.assertEqual(len(report['prompts']), 1)
            self.assertEqual(report['own_site_checks'][0]['result'], 'unavailable')
            prompts.write_text(json.dumps({'prompts': []}))
            self.assertEqual(run()['prompts'], [])
            prompts.write_text(json.dumps([]))
            observations.write_text(json.dumps([]))
            self.assertEqual(run()['observations'], [])
            for payload in ({}, {'observations': None}, {'observations': ['bad']}, {'observations': [{}]}):
                observations.write_text(json.dumps(payload))
                with self.assertRaises(ConfigError):
                    run()
            observations.write_text(json.dumps({'observations': []}))
            for payload in ({}, {'prompts': None}, {'prompts': ['bad']}, {'prompts': [{}]}):
                prompts.write_text(json.dumps(payload))
                with self.assertRaises(ConfigError):
                    run()

    def test_readiness_crawlability_needs_evidence(self):
        from seo_engine.geo import _own_site_checks
        for audit in ({'pages': [], 'issues': []},
                      {'pages': [{'url': 'https://example.test'}], 'issues': []}):
            check = _own_site_checks(audit, None)[0]
            self.assertEqual(check['result'], 'unavailable')
            self.assertIn('not sufficient', check['detail'])
        audit = {'pages': [{'url': 'https://example.test'}],
                 'issues': [{'issue_id': 'html.robots.noindex'}]}
        check = _own_site_checks(audit, None)[0]
        self.assertEqual(check['result'], 'fail')
        self.assertIn('noindex', check['detail'])
        self.assertIn('not a complete crawlability assessment', check['detail'])

    def test_gold_cases(self):
        gold = json.loads(Path('artifacts/phase-c/c0/gold-cases.json').read_text())['geo_gold']
        for case in gold[:2]:
            self.assertIn(classify_fact_match(case['fact_text'], case['page_text']), {'fail', 'needs_review'})
        case = gold[4]
        from seo_engine.geo import _safe_name
        page = case['page_url']
        self.assertEqual(_page_url_for_html(Path(_safe_name(page) + '.html'), {'pages': [{'url': page}]}, None), page)

    def test_literal_fact_matches_need_context(self):
        for fact, text in [
            ("Delivery costs $5", "Delivery costs $5 was the old price; now $20."),
            ("Home delivery is offered", "Home delivery is offered, but that claim is false."),
            ("Home delivery is not offered", "Home delivery is not offered."),
        ]:
            self.assertNotEqual(classify_fact_match(fact, text), 'pass')

    def test_fixture_without_answer_cannot_claim_observation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            prompts, observations = root / 'p.json', root / 'o.json'
            prompts.write_text(json.dumps({'prompts': [{'prompt_id': 'p', 'text': 'Question?'}]}))
            observations.write_text(json.dumps({'observations': [{'observation_id': 'o', 'prompt_id': 'p', 'provider': 'fixture', 'observed_at': '2026-01-01T00:00:00Z', 'mention': True, 'citation': True, 'cited_urls': ['https://example.test']}]}))
            row = build_geo_log(geo_mode='fixture', prompts_path=prompts, observations_path=observations, estimates_path=None, audit=None, facts_path=None, out_dir=root, run_id='test', execution_mode='fixture')['observations'][0]
            self.assertIsNone(row['mention'])
            self.assertIsNone(row['citation'])
            self.assertEqual(row['cited_urls'], [])

    def test_fact_review_requires_provenance(self):
        from seo_engine.geo import _fact_check
        facts = {'facts': [{'id': 'f1', 'text': 'Example'}]}
        row = {'fact_check': 'matches_fact_file', 'fact_ids': ['f1']}
        self.assertEqual(_fact_check(row, facts), 'not_checked')
        row['fact_check_source'] = 'reviewer'
        self.assertEqual(_fact_check(row, facts), 'matches_fact_file')
        row['fact_ids'] = ['unknown']
        self.assertEqual(_fact_check(row, facts), 'not_checked')

if __name__ == '__main__':
    unittest.main()
