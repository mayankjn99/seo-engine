"""Durable, bounded HTTP allowance for one explicitly created discovery run."""
from __future__ import annotations

import fcntl
import hashlib
import json
import os
import threading
import time
from contextlib import contextmanager
from pathlib import Path
from urllib.parse import urlunsplit
from urllib.robotparser import RobotFileParser

from seo_engine.errors import PolicyRefusal
from seo_engine.io_util import write_json
from seo_engine.policy import assert_safe_fetch_url


class DiscoverySession:
    """A run directory is trusted local state; create once, explicitly resume thereafter."""

    def __init__(self, run_id, *, run_dir, resume=False, limit=60, delay=1.0):
        if not isinstance(run_id, str) or not run_id.strip() or type(limit) is not int or not 0 <= limit <= 60 or delay < 1:
            raise PolicyRefusal('Invalid discovery run or budget')
        self.run_id, self.limit, self.delay = run_id, limit, delay
        self.path = Path(run_dir)
        self.lock = threading.RLock()
        self.state_path = self.path / 'discovery-state.json'
        self.journal_path = self.path / 'discovery-journal.jsonl'
        try:
            if not resume:
                self.path.mkdir(parents=True, exist_ok=True)
                fd = os.open(self.path / 'discovery.lock', os.O_CREAT | os.O_EXCL | os.O_RDWR, 0o600)
                os.close(fd)
                fd = os.open(self.journal_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
                os.close(fd)
                with self._locked():
                    self._save({'version': 1, 'run_id': run_id, 'limit': limit, 'delay': delay,
                                'used': 0, 'queries_used': 0, 'stopped': False,
                                'last': {}, 'pages': [], 'candidates': {}, 'verified': []})
            else:
                with self._locked():
                    self._load()
        except (OSError, ValueError, TypeError) as exc:
            raise PolicyRefusal('Discovery run state unavailable or already exists') from exc

    @contextmanager
    def _locked(self):
        with self.lock:
            try:
                fd = os.open(self.path / 'discovery.lock', os.O_RDWR | getattr(os, 'O_NOFOLLOW', 0))
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except OSError as exc:
                    os.close(fd)
                    raise PolicyRefusal('Discovery run is busy') from exc
                try:
                    yield
                finally:
                    fcntl.flock(fd, fcntl.LOCK_UN)
                    os.close(fd)
            except OSError as exc:
                raise PolicyRefusal('Discovery lock unavailable') from exc

    def _load(self):
        try:
            with self.state_path.open(encoding='utf-8') as f:
                s = json.load(f)
            if (not isinstance(s, dict) or set(s) != {'version', 'run_id', 'limit', 'delay', 'used', 'queries_used', 'stopped', 'last', 'pages', 'candidates', 'verified'}
                or s['version'] != 1 or s['run_id'] != self.run_id or s['limit'] != self.limit or s['delay'] != self.delay
                or type(s['used']) is not int or not 0 <= s['used'] <= self.limit
                or type(s['queries_used']) is not int or not 0 <= s['queries_used'] <= 5
                or type(s['stopped']) is not bool or not isinstance(s['last'], dict)
                or any(not isinstance(k, str) or type(v) not in (int, float) for k, v in s['last'].items())
                or not isinstance(s['pages'], list) or len(s['pages']) > 15 or any(not isinstance(x, str) for x in s['pages'])
                or len(set(s['pages'])) != len(s['pages']) or not isinstance(s['candidates'], dict)
                or not isinstance(s['verified'], list) or any(x not in s['pages'] or x not in s['candidates'] for x in s['verified'])
                or any(not isinstance(k, str) or not isinstance(v, dict) for k, v in s['candidates'].items())):
                raise ValueError('invalid state')
            records = self._journal()
            if not records or records[-1]['state'] != self._digest(s):
                raise ValueError('state and journal diverged')
            return s
        except (OSError, ValueError, TypeError, KeyError) as exc:
            raise PolicyRefusal('Discovery run state missing or corrupt') from exc

    @staticmethod
    def _digest(value):
        return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()

    def _journal(self):
        try:
            data = self.journal_path.read_bytes()
            if data and not data.endswith(b'\n'):
                raise ValueError('partial journal')
            records = []
            previous = None
            for line in data.splitlines():
                record = json.loads(line)
                if (not isinstance(record, dict) or set(record) != {'seq', 'previous', 'state', 'digest'}
                    or type(record['seq']) is not int or record['seq'] != len(records)
                    or record['previous'] != previous or not isinstance(record['state'], str)
                    or len(record['state']) != 64
                    or record['digest'] != self._digest({k: record[k] for k in ('seq', 'previous', 'state')})):
                    raise ValueError('invalid journal')
                previous = record['digest']
                records.append(record)
            return records
        except (OSError, ValueError, TypeError, KeyError) as exc:
            raise PolicyRefusal('Discovery journal missing or corrupt') from exc

    def _save(self, state):
        records = self._journal()
        if records:
            # No state change is accepted unless the last durable record matches disk.
            try:
                with self.state_path.open(encoding='utf-8') as f:
                    disk = json.load(f)
                if self._digest(disk) != records[-1]['state']:
                    raise ValueError('state and journal diverged')
            except (OSError, ValueError, TypeError) as exc:
                raise PolicyRefusal('Discovery run state missing or corrupt') from exc
        elif self.state_path.exists():
            raise PolicyRefusal('Discovery journal is empty')
        record = {'seq': len(records), 'previous': records[-1]['digest'] if records else None,
                  'state': self._digest(state)}
        record['digest'] = self._digest(record)
        # Journal first: an interrupted commit fails closed on the next load.
        fd = os.open(self.journal_path, os.O_WRONLY | os.O_APPEND | getattr(os, 'O_NOFOLLOW', 0))
        with os.fdopen(fd, 'ab') as f:
            f.write((json.dumps(record, sort_keys=True, separators=(',', ':')) + '\n').encode())
            f.flush()
            os.fsync(f.fileno())
        write_json(self.state_path, state)
        fd = os.open(self.path, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)

    @property
    def used(self):
        with self._locked():
            return self._load()['used']

    @property
    def queries_used(self):
        with self._locked():
            return self._load()['queries_used']

    def reserve_queries(self, count):
        with self._locked():
            s = self._load()
            if type(count) is not int or count < 0 or s['stopped'] or s['queries_used'] + count > 5:
                raise PolicyRefusal('Discovery search query budget exceeded or stopped')
            s['queries_used'] += count
            self._save(s)

    def register(self, row, own_url):
        with self._locked():
            s = self._load()
            # Keep the original normalized evidence and own-host scope, never caller flags.
            record = {'row': row.copy(), 'own_url': own_url}
            previous = s['candidates'].get(row['url'])
            if previous is not None and previous != record:
                raise PolicyRefusal('Candidate evidence conflicts with run state')
            s['candidates'][row['url']] = record
            self._save(s)

    def candidate(self, row, *, reserve=False, require_verified=False):
        from seo_engine.discovery import classify, canonical_url
        with self._locked():
            s = self._load()
            url = row.get('url')
            record = s['candidates'].get(url)
            if not isinstance(record, dict) or set(record) != {'row', 'own_url'} or not isinstance(record['row'], dict):
                raise PolicyRefusal('Candidate evidence missing')
            original = record['row']
            # Only verification outcome fields may differ from the registered record.
            if any(row.get(k) != v for k, v in original.items() if k not in ('eligible', 'url_verification')) or set(row) != set(original):
                raise PolicyRefusal('Candidate evidence changed')
            label, _ = classify(original)
            own = assert_safe_fetch_url(record['own_url']).hostname.lower()
            host = assert_safe_fetch_url(url).hostname.lower()
            if (original.get('session_id') != self.run_id or not original.get('candidate')
                or label != original.get('classification') or label in ('unrelated', 'unclassified')
                or host == own or host.endswith('.' + own) or canonical_url(url) != original.get('canonical_url')):
                raise PolicyRefusal('Candidate is not eligible under discovery policy')
            if require_verified and url not in s['verified']:
                raise PolicyRefusal('Candidate has not been verified')
            if reserve:
                if s['stopped']:
                    raise PolicyRefusal('Discovery run stopped')
                if url not in s['pages']:
                    if len(s['pages']) >= 15:
                        raise PolicyRefusal('Competitor verification URL budget exceeded')
                    s['pages'].append(url)
                    self._save(s)
            return original.copy()

    def mark_verified(self, url):
        with self._locked():
            s = self._load()
            if s['stopped'] or url not in s['pages'] or url not in s['candidates']:
                raise PolicyRefusal('Candidate verification cannot be recorded')
            if url not in s['verified']:
                s['verified'].append(url)
                self._save(s)

    def stop(self):
        with self._locked():
            s = self._load()
            s['stopped'] = True
            self._save(s)

    def request(self, url, transport):
        parsed = assert_safe_fetch_url(url)
        if parsed.scheme != 'https':
            raise PolicyRefusal('Verification requires HTTPS')
        with self._locked():
            s = self._load()
            if s['stopped'] or s['used'] >= self.limit:
                raise PolicyRefusal('Discovery HTTP budget exhausted or stopped')
            host = parsed.hostname.lower()
            elapsed = time.time() - s['last'].get(host, 0)
            if elapsed < self.delay:
                time.sleep(self.delay - elapsed)
            # Persist before transport; a crash consumes the reserved request.
            s['used'] += 1
            s['last'][host] = time.time()
            self._save(s)
            try:
                response = transport(url)
            finally:
                s['last'][host] = time.time()
                self._save(s)
            if response.get('status') in (429, 503):
                s['stopped'] = True
                self._save(s)
            return response


def verify_result(result, session, *, approved=False, transport=None):
    if not isinstance(session, DiscoverySession) or result.get('session_id') != session.run_id:
        raise PolicyRefusal('Candidate and verification session must belong to the same run')
    if not approved:
        raise PolicyRefusal('Live URL verification requires explicit approval')
    result = session.candidate(result, reserve=True)
    if transport is None:
        from seo_engine.providers.searxng import get_resource
        transport = get_resource
    url = result['url']
    parsed = assert_safe_fetch_url(url)
    robots_url = urlunsplit((parsed.scheme, parsed.netloc, '/robots.txt', '', ''))
    robots = session.request(robots_url, transport)
    if robots.get('status') != 200 or not isinstance(robots.get('body'), str):
        return {**result, 'url_verification': 'robots_unavailable', 'eligible': False}
    parser = RobotFileParser()
    parser.parse(robots['body'].splitlines())
    if not parser.can_fetch('seo-engine', url):
        session.stop()
        return {**result, 'url_verification': 'robots_disallowed', 'eligible': False}
    # Reload evidence immediately before the page request.
    session.candidate(result)
    page = session.request(url, transport)
    ok = page.get('status') == 200
    if ok:
        session.mark_verified(url)
    return {**result, 'url_verification': 'verified' if ok else 'unavailable', 'eligible': ok}
