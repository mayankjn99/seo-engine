import json
import unittest
from pathlib import Path

from seo_engine.backlinks import build_report, classify_page, import_candidates, prospect_queries, review_candidate
from jsonschema import Draft202012Validator
from seo_engine.providers.gsc_export import parse_gsc_export

GOLD = json.loads(Path('artifacts/phase-c/c0/gold-cases.json').read_text())['backlink_gold']
TARGETS = {'textile-bengaluru': 'https://bengaluru-textiles.example.test/',
           'bakery-mysuru': 'https://mysuru-bakery.example.test/'}


class BacklinkTests(unittest.TestCase):
    def test_frozen_gold_replay(self):
        responses = json.loads(Path('fixtures/c5/responses.json').read_text())
        report = build_report(responses=responses, execution_mode='fixture')
        by_id = {row['id']: row for row in GOLD}
        self.assertEqual({p['evidence_id'] for p in report['pages']}, set(by_id))
        for page in report['pages']:
            row = by_id[page['evidence_id']]
            self.assertEqual(page['class'], row['class'], row['id'])
            if row.get('rel'):
                self.assertEqual(page['links'][0]['rel'], row['rel'])
            if row.get('final_url'):
                self.assertEqual(page['final_url'], row['final_url'])

    def test_unverified_leads_and_failures(self):
        gsc = parse_gsc_export({'rows': [], 'links': [{'linking_domain': 'example.test'}]}, fixture=True)
        leads = import_candidates(operator_rows=[{'url': 'https://example.test/', 'evidence': 'local directory'}], gsc_result=gsc)
        self.assertEqual([x['class'] for x in leads], ['prospect', 'unknown'])
        self.assertEqual(classify_page('https://example.test/', 'https://target.test/', status=200, failure='robots')['class'], 'unknown')
        self.assertEqual(classify_page('https://example.test/', 'https://target.test/', status=200, html='<a href="https://target.test.evil/">x</a>')['class'], 'no_link')

    def test_report_schema_and_fixture_guard(self):
        row = {'source_url': 'https://example.test/', 'target_url': 'https://target.test/',
               'status': 200, 'html': '<a href="https://target.test/" rel="ugc">link</a>',
               'fixture': True, 'retrieved_at': '2026-12-21'}
        report = build_report(responses=[row], execution_mode='fixture')
        schema = json.loads(Path('artifacts/phase-c/c5/backlink-opportunities.schema.json').read_text())
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(schema).validate(report)
        with self.assertRaises(ValueError):
            build_report(responses=[row], execution_mode='offline_import')
        with self.assertRaises(ValueError):
            build_report(responses=[{**row, 'fixture': 'false'}], execution_mode='fixture')
        with self.assertRaises(TypeError):
            build_report(responses=[], execution_mode='fixture', pages=[{'class': 'observed_link'}])
        with self.assertRaises(TypeError):
            build_report(responses=[], execution_mode='fixture', reviews=[{'outreach_draft': 'forged'}])
        forged = {**row, 'html': '<p>No href</p>', 'class': 'observed_link', 'links': [{'href': 'https://target.test/'}]}
        self.assertEqual(build_report(responses=[forged], execution_mode='fixture')['pages'][0]['class'], 'no_link')

    def test_base_href_is_unknown(self):
        page = classify_page('https://source.test/', 'https://target.test/', status=200,
                             html='<base href="https://target.test/"><a href="about">Link</a>')
        self.assertEqual(page['class'], 'unknown')
        self.assertEqual(page['failure'], 'base_href_resolution_unavailable')

    def test_consumer_integrates_supplied_evidence(self):
        data = json.loads(Path('fixtures/c5/consumer-input.json').read_text())
        result = build_report(execution_mode='fixture', **data)
        self.assertEqual([x['class'] for x in result['candidates']], ['prospect', 'unknown'])
        review = result['reviews'][0]
        self.assertEqual(review['outreach_status'], 'draft_only')
        self.assertIn('Synthetic Textile Initiative', review['outreach_draft'])
        self.assertEqual(review['listing_inconsistencies'][0]['field'], 'phone')
        self.assertTrue(review['score_reasons'])
        schema = json.loads(Path('artifacts/phase-c/c5/backlink-opportunities.schema.json').read_text())
        Draft202012Validator(schema).validate(result)
        with self.assertRaises(ValueError):
            build_report(responses=[], execution_mode='offline_import', operator_rows=data['operator_rows'])
        with self.assertRaises(ValueError):
            build_report(responses=[], execution_mode='offline_import', gsc_payload=data['gsc_payload'])
        with self.assertRaises(ValueError):
            build_report(responses=[], execution_mode='fixture', review_inputs=data['review_inputs'])
        empty = build_report(responses=[], execution_mode='fixture')
        self.assertTrue(any('candidate imports' in x for x in empty['unavailable']))

    def test_review_and_queries(self):
        page = classify_page('https://example.test/', 'https://target.test/', status=200, html='<p>Directory</p>', prospect=True)
        result = review_candidate(page, relevance_evidence='Local directory', business='Example', listing_facts={'phone': '123'}, confirmed_facts={'phone': '456'})
        self.assertEqual(result['listing_inconsistencies'][0]['field'], 'phone')
        self.assertEqual(result['outreach_status'], 'draft_only')
        self.assertNotIn('domain_authority', str(result))
        self.assertLessEqual(len(prospect_queries(business='Example', locality='Town', entity='bakery', partners=['a', 'b', 'c'])), 5)

if __name__ == '__main__':
    unittest.main()
