import json
import unittest
import tempfile
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

from seo_engine.discovery import analysis_urls, discover, generate_queries
from seo_engine.errors import PolicyRefusal
from seo_engine.providers.searxng import search
from seo_engine.providers.discovery_http import DiscoverySession, verify_result


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def session(self, run_id, **kwargs):
        return DiscoverySession(run_id, run_dir=Path(self.tmp.name) / run_id, **kwargs)

    def test_gold_both_sectors(self):
        gold = json.loads(Path('artifacts/phase-c/c0/gold-cases.json').read_text())['competitor_gold']
        for sector, own in [('textile-bengaluru', 'https://bengaluru-textiles.example.test'), ('bakery-mysuru', 'https://mysuru-bakery.example.test')]:
            rows = [{k: v for k, v in row.items() if k not in {'label', 'reason', 'relevant', 'dedupe_of'}} for row in gold[sector]]
            result = discover({'kind': 'fixture', 'results': rows}, own)
            self.assertEqual([r['classification'] for r in result['results']], [r['label'] for r in gold[sector]])
            self.assertTrue(all(not r['eligible'] for r in result['results'] if r['classification'] in {'own_host', 'duplicate', 'unrelated'}))
            self.assertTrue(all(r['position'] is None for r in result['results']))
            self.assertTrue(all(not r['eligible'] for r in result['results']))

    def test_provenance_dedupe_and_local_agent(self):
        packet = {'kind': 'local_agent', 'source': 'agent', 'observed_at': '2026-12-21', 'locality': 'Mysuru', 'language': 'en', 'results': [
            {'url': 'https://example.org/page?utm_source=x', 'query': 'bread', 'title': 'Fresh bread', 'position': 3},
            {'url': 'https://example.org/page', 'query': 'bread'}, {'url': 'http://127.0.0.1/'}]}
        result = discover(packet, 'https://own.example')
        self.assertEqual([r['classification'] for r in result['results']], ['search_competitor', 'duplicate'])
        self.assertEqual(result['results'][0]['position'], 3)
        self.assertEqual(result['results'][0]['locality'], 'Mysuru')
        self.assertEqual(result['status'], 'partial')
        self.assertEqual(result['results'][0]['url_verification'], 'not_fetched')

    def test_adapter_mock_and_refusal(self):
        q = generate_queries(service='bread', locality='Mysuru', language='en')
        with self.assertRaises(PolicyRefusal):
            search('https://search.example/search', q)
        session = self.session('adapter-test')
        payload = {'results': [{'url': 'https://bakery.example/', 'title': 'Bread'}]}
        packet = search('https://search.example/search', q, authorized_self_managed=True, session=session, transport=lambda *_: {'status': 200, 'body': json.dumps(payload)})
        result = discover(packet, 'https://own.example')
        self.assertIsNone(result['results'][0]['position'])
        self.assertEqual(result['results'][0]['query'], 'bread Mysuru')
        bad = search('https://search.example/search', q, authorized_self_managed=True, session=session, transport=lambda *_: {'status': 200, 'body': '{}'})
        self.assertTrue(bad['errors'])
        with self.assertRaises(PolicyRefusal):
            search('https://127.0.0.1/search', q, authorized_self_managed=True, transport=lambda *_: {'status': 200, 'body': json.dumps(payload)})

    def test_later_relevant_page_and_verification_budget(self):
        packet = {'kind': 'import', 'results': [
            {'url': 'https://other.example/tea', 'title': 'Tea', 'query': 'bread Mysuru'},
            {'url': 'https://other.example/bread', 'title': 'Fresh bread', 'query': 'bread Mysuru'}]}
        budget = self.session('verify-test', limit=2)
        rows = discover(packet, 'https://own.example', session=budget)['results']
        self.assertEqual([r['classification'] for r in rows], ['unrelated', 'search_competitor'])
        def mock(url):
            return {'status': 200, 'body': 'User-agent: *\nAllow: /' if url.endswith('/robots.txt') else 'page'}
        with self.assertRaises(PolicyRefusal):
            verify_result(rows[1], budget, transport=mock)
        verified = verify_result(rows[1], budget, approved=True, transport=mock)
        self.assertTrue(verified['eligible'])
        self.assertEqual(analysis_urls({'results': [verified]}, session=budget), [verified['url']])
        self.assertEqual(budget.used, 2)
        with self.assertRaises(PolicyRefusal):
            verify_result(rows[1], budget, approved=True, transport=mock)

    def test_search_and_verification_share_budget(self):
        budget = self.session('shared-test', limit=1)
        response = {'status': 200, 'body': json.dumps({'results': [{'url': 'https://other.example/', 'title': 'Fresh bread'}]})}
        packet = search('https://search.example/search', [{'query': 'bread'}], authorized_self_managed=True, session=budget, transport=lambda _: response)
        row = discover(packet, 'https://own.example', session=budget)['results'][0]
        with self.assertRaises(PolicyRefusal):
            verify_result(row, budget, approved=True, transport=lambda _: response)

    def test_searxng_gold_without_labels_and_robots_refusal(self):
        gold = json.loads(Path('artifacts/phase-c/c0/gold-cases.json').read_text())['competitor_gold']['textile-bengaluru']
        payload = {'results': [{'url': r['url'], 'title': r['title']} for r in gold[:1]]}
        budget = self.session('gold-test', limit=3)
        packet = search('https://search.example/search', [{'query': gold[0]['query']}], authorized_self_managed=True, session=budget,
                        transport=lambda _: {'status': 200, 'body': json.dumps(payload)})
        row = discover(packet, 'https://own.example', session=budget)['results'][0]
        self.assertEqual(row['classification'], 'business_competitor')
        checked = verify_result(row, budget, approved=True, transport=lambda _: {'status': 200, 'body': 'User-agent: *\nDisallow: /'})
        self.assertFalse(checked['eligible'])
        self.assertEqual(checked['url_verification'], 'robots_disallowed')
        self.assertEqual(budget.used, 2)

    @patch('seo_engine.providers.discovery_http.time.sleep')
    def test_repeated_search_and_reopened_run_cannot_reset_limits(self, _sleep):
        session = self.session('repeated-test')
        mock = lambda _: {'status': 200, 'body': '{"results": []}'}
        for _ in range(5):
            search('https://search.example/search', [{'query': 'bread'}], authorized_self_managed=True, session=session, transport=mock)
        reopened = self.session('repeated-test', resume=True)
        self.assertIsNot(reopened, session)
        self.assertEqual(reopened.queries_used, 5)
        with self.assertRaises(PolicyRefusal):
            search('https://search.example/search', [{'query': 'bread'}], authorized_self_managed=True, session=reopened, transport=mock)
        with self.assertRaises(PolicyRefusal):
            search('https://search.example/search', [{'query': 'bread'}], authorized_self_managed=True, transport=mock)
        with self.assertRaises(PolicyRefusal):
            self.session('repeated-test', limit=10, resume=True)

    @patch('seo_engine.providers.discovery_http.time.sleep')
    def test_fifteen_pages_and_mismatched_session(self, _sleep):
        session = self.session('pages-test')
        other = self.session('other-test')
        packet = {'kind': 'import', 'results': [
            {'url': f'https://site{i}.example/bread', 'title': 'Bread', 'query': 'bread'} for i in range(16)]}
        rows = discover(packet, 'https://own.example', session=session)['results']
        mock = lambda u: {'status': 200, 'body': 'User-agent: *\nAllow: /'}
        with self.assertRaises(PolicyRefusal):
            verify_result(rows[0], other, approved=True, transport=mock)
        for row in rows[:15]:
            self.assertTrue(verify_result(row, session, approved=True, transport=mock)['eligible'])
        with self.assertRaises(PolicyRefusal):
            verify_result(rows[15], self.session('pages-test', resume=True), approved=True, transport=mock)
        self.assertEqual(session.used, 30)

    @patch('seo_engine.providers.discovery_http.time.sleep')
    def test_total_requests_exhaustion(self, _sleep):
        session = self.session('request-cap')
        mock = lambda _: {'status': 200, 'body': 'ok'}
        for _ in range(60):
            session.request('https://target.example/', mock)
        with self.assertRaises(PolicyRefusal):
            session.request('https://target.example/', mock)

    def test_restart_reserves_before_failed_transport(self):
        session = self.session('restart', limit=1)
        with self.assertRaises(RuntimeError):
            session.request('https://target.example/', lambda _: (_ for _ in ()).throw(RuntimeError()))
        code = """from seo_engine.providers.discovery_http import DiscoverySession
from seo_engine.errors import PolicyRefusal
import sys
s = DiscoverySession('restart', run_dir=sys.argv[1], resume=True, limit=1)
try:
 s.request('https://target.example/', lambda _: (_ for _ in ()).throw(AssertionError('network called')))
except PolicyRefusal:
 sys.exit(0)
sys.exit(1)
"""
        result = subprocess.run([sys.executable, '-c', code, str(Path(self.tmp.name) / 'restart')], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_concurrent_and_corrupt_run_fail_closed(self):
        import fcntl
        session = self.session('locked')
        lock_path = Path(self.tmp.name) / 'locked' / 'discovery.lock'
        with lock_path.open('r+') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            with self.assertRaises(PolicyRefusal):
                session.request('https://target.example/', lambda _: self.fail('network called'))
        (lock_path.parent / 'discovery-state.json').write_text('{broken')
        with self.assertRaises(PolicyRefusal):
            self.session('locked', resume=True)
        with self.assertRaises(PolicyRefusal):
            session.request('https://target.example/', lambda _: self.fail('network called'))
        with self.assertRaises(PolicyRefusal):
            self.session('missing', resume=True)

    def test_forged_artifact_and_modified_candidate(self):
        session = self.session('evidence')
        row = discover({'kind': 'import', 'results': [{'url': 'https://bread.example/', 'query': 'bread', 'title': 'Bread'}]}, 'https://own.example', session=session)['results'][0]
        forged = {**row, 'candidate': True, 'eligible': True, 'url_verification': 'verified', 'url': 'https://evil.example/'}
        with self.assertRaises(PolicyRefusal):
            verify_result(forged, session, approved=True, transport=lambda _: self.fail('network called'))
        self.assertEqual(analysis_urls({'results': [forged]}, session=session), [])
        self.assertEqual(analysis_urls({'results': [{**row, 'eligible': True, 'url_verification': 'verified'}]}, session=session), [])
        with self.assertRaises(PolicyRefusal):
            analysis_urls({'results': [forged]})
        mock = lambda u: {'status': 200, 'body': 'User-agent: *\nAllow: /'}
        verified = verify_result(row, session, approved=True, transport=mock)
        reopened = self.session('evidence', resume=True)
        self.assertEqual(analysis_urls({'results': [verified]}, session=reopened), [row['url']])
        self.assertEqual(analysis_urls({'results': [{**verified, 'title': 'changed'}]}, session=reopened), [])
        other = self.session('different')
        self.assertEqual(analysis_urls({'results': [verified]}, session=other), [])

    def test_valid_json_budget_and_verification_tampering_refused_after_restart(self):
        for field in ('budget', 'verified'):
            session = self.session(field, limit=2)
            row = discover({'kind': 'import', 'results': [{'url': 'https://bread.example/', 'query': 'bread', 'title': 'Bread'}]}, 'https://own.example', session=session)['results'][0]
            session.candidate(row, reserve=True)
            session.request('https://target.example/', lambda _: {'status': 200, 'body': ''})
            path = Path(self.tmp.name) / field / 'discovery-state.json'
            state = json.loads(path.read_text())
            if field == 'budget':
                state['used'] = 0
            else:
                state['verified'] = [row['url']]
            path.write_text(json.dumps(state))
            code = """from seo_engine.providers.discovery_http import DiscoverySession
from seo_engine.errors import PolicyRefusal
import sys
try:
 DiscoverySession(sys.argv[1], run_dir=sys.argv[2], resume=True, limit=2)
except PolicyRefusal:
 sys.exit(0)
sys.exit(1)
"""
            result = subprocess.run([sys.executable, '-c', code, field, str(path.parent)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(analysis_urls({'results': [row]}, session=session), [])

    def test_missing_partial_and_divergent_journal_refused(self):
        for name in ('missing', 'partial', 'missing_state', 'divergent'):
            session = self.session(name)
            root = Path(self.tmp.name) / name
            journal = root / 'discovery-journal.jsonl'
            if name == 'missing':
                journal.unlink()
            elif name == 'partial':
                with journal.open('ab') as f:
                    f.write(b'{"seq":')
            elif name == 'missing_state':
                (root / 'discovery-state.json').unlink()
            else:
                # Simulate a crash after journaling but before state replacement.
                state = json.loads((root / 'discovery-state.json').read_text())
                state['used'] = 1
                record = {'seq': 1, 'previous': session._journal()[-1]['digest'], 'state': session._digest(state)}
                record['digest'] = session._digest(record)
                with journal.open('a') as f:
                    f.write(json.dumps(record) + '\n')
            with self.assertRaises(PolicyRefusal):
                self.session(name, resume=True)
            with self.assertRaises(PolicyRefusal):
                session.request('https://target.example/', lambda _: self.fail('network called'))

    def test_malformed_manual(self):
        self.assertEqual(discover({}, 'https://own.example')['status'], 'partial')
        result = discover({'kind': 'manual', 'results': [{'url': 'https://other.example'}]}, 'https://own.example')
        self.assertFalse(result['discovery_performed'])
        self.assertFalse(result['results'][0]['eligible'])
