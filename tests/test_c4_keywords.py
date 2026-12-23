import json
import tempfile
import unittest
from pathlib import Path

from seo_engine.errors import ConfigError
from seo_engine.gap import _clusters
from seo_engine.keywords import classify_intent
from seo_engine.providers.gsc_export import load_gsc_export
from seo_engine.terms import _lexical_ngrams


class KeywordTests(unittest.TestCase):
    def test_gold_intent(self):
        gold = json.loads(Path('artifacts/phase-c/c0/gold-cases.json').read_text())['intent_gold']
        matches = sum(classify_intent(row['phrase']) == row['intent'] for row in gold)
        self.assertGreaterEqual(matches / len(gold), .9)

    def test_cluster_and_unicode_deterministic(self):
        phrases = ['bread sourdough', 'sourdough baking', 'cake recipe']
        self.assertEqual(_clusters(phrases), _clusters(list(reversed(phrases))))
        self.assertEqual(_clusters(phrases)[0]['member_phrases'], ['bread sourdough', 'sourdough baking'])
        self.assertTrue(_lexical_ngrams('ಕನ್ನಡ ಬಟ್ಟೆಗಳು ಕನ್ನಡ ಬಟ್ಟೆಗಳು'))

    def test_gsc_validation_and_nulls(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'gsc.json'
            def load(row):
                path.write_text(json.dumps({'rows': [row]}))
                return load_gsc_export(path, fixture=True)['rows'][0]
            row = load({'query': 'cake', 'date': '2026-12-01', 'device': 'MOBILE', 'country': 'IND'})
            self.assertIsNone(row['position'])
            self.assertIsNone(row['impressions'])
            for field, value in [('date', '2026-99-01'), ('device', 'PHONE'), ('country', 'india'), ('position', 0), ('ctr', 2), ('clicks', -1)]:
                with self.subTest(field=field), self.assertRaises(ConfigError):
                    load({'query': 'cake', field: value})

class KeywordAnalysisTests(unittest.TestCase):
    def test_tfidf_and_comparable_periods(self):
        from seo_engine.keywords import lexical_tfidf, comparable_decay
        values = lexical_tfidf({'a': 'bread bread cake', 'b': 'bread sourdough'})
        self.assertGreater(values['b']['sourdough'], values['b']['bread'])
        base = {'query': 'cake', 'page': 'https://example.test/cake', 'property': 'sc-domain:example.test',
                'country': 'IND', 'device': 'MOBILE', 'clicks': 5, 'impressions': 100}
        first = {**base, 'start_date': '2026-01-01', 'end_date': '2026-01-31'}
        second = {**base, 'start_date': '2026-03-01', 'end_date': '2026-03-31', 'clicks': 3}
        self.assertEqual(comparable_decay([first, second])[0]['clicks_change'], -2)
        self.assertEqual(comparable_decay([first, {**second, 'device': 'DESKTOP'}]), [])
        self.assertEqual(comparable_decay([first, {**second, 'end_date': '2026-03-30'}]), [])

    def test_frozen_seeds_remain_hypotheses(self):
        from seo_engine.gap import build_gap_report
        gold = json.loads(Path('artifacts/phase-c/c0/gold-cases.json').read_text())['keyword_gold']
        from tests.helpers import REPO, run_cli
        with tempfile.TemporaryDirectory() as tmp:
            for name, fixture in (('own', 'own-site'), ('competitors', 'competitors')):
                result = run_cli(['extract', '--mode', 'fixture', '--fixture-dir', str(REPO / 'fixtures' / fixture), '--out', str(Path(tmp) / name)])
                self.assertEqual(result.returncode, 0, result.stderr)
            own = json.loads((Path(tmp) / 'own' / 'extraction-record.json').read_text())
            competitors = json.loads((Path(tmp) / 'competitors' / 'extraction-record.json').read_text())
            for key in ('textile_seeds_are_hypotheses', 'bakery_seeds_are_hypotheses'):
                path = Path(tmp) / 'seeds.txt'
                path.write_text('\n'.join(gold[key]))
                output = Path(tmp) / key
                output.mkdir()
                result = build_gap_report(own=own, competitors=competitors, seeds_path=path, gsc_rows=None,
                                          out_dir=output, run_id='seeds', execution_mode='fixture')
                for phrase in gold[key]:
                    matches = [row for row in result['rows'] if row['phrase'] == phrase]
                    self.assertTrue(matches, phrase)
                    self.assertTrue(any(source['data_class'] == 'operator_seed_hypothesis' for row in matches for source in row['sources']))
                    self.assertTrue(all(row['volume'] is None and row['rank'] is None for row in matches))

class AdversarialImportTests(unittest.TestCase):
    def test_fixture_and_missing_metrics_and_dimensions(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'gsc.json'
            def load(row, fixture=True):
                path.write_text(json.dumps({'fixture': False, 'rows': [row], 'links': [{'linking_domain': 'example.test'}]}))
                return load_gsc_export(path, fixture=fixture)
            result = load({'query': 'cake', 'clicks': '', 'impressions': 5})
            self.assertTrue(result['rows'][0]['fixture'])
            self.assertTrue(result['unknown_fields']['links'][0]['fixture'])
            self.assertIsNone(result['rows'][0]['clicks'])
            result = load({'query': 'cake', 'clicks': 1, 'impressions': ''})
            self.assertIsNone(result['rows'][0]['impressions'])
            for row in ({'query': 'cake', 'country': 'ZZZ'}, {'query': 'cake', 'page': 123}):
                with self.subTest(row=row), self.assertRaises(ConfigError):
                    load(row)

    def test_competitor_pages_never_map_as_own(self):
        from seo_engine.gap import build_gap_report
        from tests.helpers import REPO, run_cli
        with tempfile.TemporaryDirectory() as tmp:
            for name, fixture in (('own', 'own-site'), ('competitors', 'competitors')):
                result = run_cli(['extract', '--mode', 'fixture', '--fixture-dir', str(REPO / 'fixtures' / fixture), '--out', str(Path(tmp) / name)])
                self.assertEqual(result.returncode, 0, result.stderr)
            own = json.loads((Path(tmp) / 'own' / 'extraction-record.json').read_text())
            competitors = json.loads((Path(tmp) / 'competitors' / 'extraction-record.json').read_text())
            competitor_url = 'https://competitor.example.test/unique-topic'
            competitors['pages'][0]['source_url'] = competitor_url
            competitors['pages'][0]['sitemap_topics'] = [{'topic': 'unique topic', 'url': competitor_url, 'source_sitemap_url': 'https://competitor.example.test/sitemap.xml'}]
            seeds = Path(tmp) / 'seeds.txt'
            seeds.write_text('unique-topic\n')
            out = Path(tmp) / 'out'
            out.mkdir()
            report = build_gap_report(own=own, competitors=competitors, seeds_path=seeds, gsc_rows=None, out_dir=out,
                                      run_id='adversarial', execution_mode='fixture', fetched_urls=[competitor_url])
            self.assertTrue(any(row['phrase'] == 'unique-topic' and row['gap_kind'] == 'seed_without_page' for row in report['rows']))
            self.assertTrue(any(row['topic'] == 'unique topic' and row['mapped_url'] is None for row in report['page_map']))
            self.assertNotIn(competitor_url, [row['mapped_url'] for row in report['page_map']])

class GscCorrectionTests(unittest.TestCase):
    def test_legacy_cli_fixture_provenance_refused_in_live_mode(self):
        from tests.helpers import run_cli
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            record = {'execution_mode': 'live_public', 'evidence_tag': 'verified_source_observation', 'pages': []}
            for name in ('own', 'competitors'):
                (root / (name + '.json')).write_text(json.dumps(record))
            export = root / 'gsc.json'
            export.write_text(json.dumps({'fixture': True, 'execution_mode': 'live_credentialed',
                                          'gsc_query_rows': [{'query': 'cake'}]}))
            result = run_cli(['gap', '--mode', 'live_public', '--own', str(root / 'own.json'),
                              '--competitors', str(root / 'competitors.json'), '--gsc', str(export),
                              '--out', str(root / 'out')])
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('fixture', result.stderr.lower())

    def test_conflicting_daily_and_reporting_period_rejected(self):
        from seo_engine.providers.gsc_export import parse_gsc_export
        from seo_engine.keywords import comparable_decay
        base = {'query': 'q', 'page': 'https://example.test/', 'property': 'sc-domain:example.test',
                'country': 'IND', 'device': 'MOBILE', 'clicks': 2, 'impressions': 10}
        first = {**base, 'date': '2026-02-01', 'start_date': '2026-01-01', 'end_date': '2026-01-31'}
        second = {**base, 'start_date': '2026-03-01', 'end_date': '2026-03-31'}
        with self.assertRaises(ConfigError):
            parse_gsc_export({'rows': [first, second]}, fixture=False)
        self.assertEqual(comparable_decay([first, second]), [])

    def test_malformed_and_metric_consistency(self):
        from seo_engine.providers.gsc_export import parse_gsc_export
        for payload in ({}, {'rows': None}, {'rows': [], 'links': [1]},
                        {'rows': [], 'links': [{'linking_domain': 42}]},
                        {'rows': [{'query': 'q', 'clicks': 1, 'impressions': 10, 'ctr': .9}]},
                        {'rows': [{'query': 'q', 'clicks': 0, 'impressions': 0, 'ctr': .01}]}):
            with self.subTest(payload=payload), self.assertRaises(ConfigError):
                parse_gsc_export(payload, fixture=False)
        result = parse_gsc_export({'rows': [{'query': 'q', 'clicks': 1, 'impressions': 9, 'ctr': .11}]}, fixture=False)
        self.assertEqual(result['rows'][0]['ctr'], .11)
        result = parse_gsc_export({'rows': [{'query': 'q', 'fixture': True}]}, fixture=False)
        self.assertTrue(result['rows'][0]['fixture'])
        self.assertEqual(result['execution_mode'], 'fixture')

    def test_cli_rejects_bad_export(self):
        from tests.helpers import REPO, run_cli
        with tempfile.TemporaryDirectory() as tmp:
            for name, fixture in (('own', 'own-site'), ('competitors', 'competitors')):
                result = run_cli(['extract', '--mode', 'fixture', '--fixture-dir', str(REPO / 'fixtures' / fixture), '--out', str(Path(tmp) / name)])
                self.assertEqual(result.returncode, 0, result.stderr)
            path = Path(tmp) / 'bad.json'
            path.write_text(json.dumps({'rows': [{'query': 'cake', 'country': 'ZZZ'}]}))
            result = run_cli(['gap', '--own', str(Path(tmp) / 'own' / 'extraction-record.json'),
                              '--competitors', str(Path(tmp) / 'competitors' / 'extraction-record.json'),
                              '--gsc', str(path), '--out', str(Path(tmp) / 'gap')])
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('Invalid GSC country', result.stderr)

    def test_live_gap_rejects_fixture_rows(self):
        from seo_engine.gap import build_gap_report
        record = {'execution_mode': 'live_public', 'evidence_tag': 'verified_source_observation', 'pages': []}
        with tempfile.TemporaryDirectory() as tmp, self.assertRaises(ConfigError):
            build_gap_report(own=record, competitors=record, seeds_path=None,
                             gsc_rows=[{'query': 'q', 'fixture': True}], out_dir=Path(tmp),
                             run_id='mixed', execution_mode='live_public')
