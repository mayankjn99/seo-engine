"""Fixture product pipeline with explicit provenance and resumable synthesis."""
from __future__ import annotations
import hashlib
import json
from copy import deepcopy
from pathlib import Path
from urllib.parse import urlsplit
from seo_engine.config import resolve_path
from seo_engine.io_util import read_json, read_url_list, write_json, write_text_atomic
from seo_engine.pipeline import run_pipeline
from seo_engine.errors import ConfigError
from seo_engine.paths import DEFAULT_CONFIG, DEFAULT_FIXTURE_DIR


def _hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _synthesize(out_dir, opportunities, facts):
    from seo_engine.actions import build_actions
    from seo_engine.content_plan import build_content_plan
    write_json(out_dir / 'actions.json', build_actions(opportunities))
    write_json(out_dir / 'content-plan.json', build_content_plan(opportunities, facts))


def _render(out_dir, manifest, inference=None):
    actions = read_json(out_dir / 'actions.json')
    content = read_json(out_dir / 'content-plan.json')
    audit = read_json(out_dir / 'audit' / 'audit-report.json')
    gap = read_json(out_dir / 'gap' / 'gap-report.json')
    lines = ['# Fixture analysis', '', 'Synthetic fixture data; this is not a live site assessment.',
             f"Configured site: {manifest['configured_site']}", f"Fixture target analyzed: {manifest['fixture_target']}",
             '', '## Stage status']
    lines += [f'- {name}: {status}' for name, status in manifest['stages'].items()]
    lines += ['', '## Findings', f"- Pages requested: {audit.get('coverage', {}).get('urls_requested', 'unknown')}",
              f"- Gap rows: {len(gap.get('rows', []))}; these are content comparisons, not measured demand.",
              f"- Reviewable actions: {len(actions.get('actions', []))}; content briefs: {len(content.get('briefs', []))}."]
    for action in actions.get('actions', [])[:10]:
        citations = ', '.join(str(e.get('id')) for e in action.get('evidence', []))
        lines.append(f"- {action.get('priority')}: {action.get('title')} (evidence: {citations})")
    lines += ['', '## Artifacts'] + [f'- {path}' for path in manifest['artifacts']]
    lines += ['', '## Limitations'] + [f'- {item}' for item in manifest['limitations']]
    if inference is not None:
        lines += ['', '## Local inference', 'Validated result: format and citation membership only. Claims remain unverified and require human review.']
        lines += ['- ' + c['text'].replace('\n', ' ') + ' (evidence: ' + ', '.join(c['citations']) + '; support unverified; human review required)' for c in inference.get('claims', [])] or ['No claims were returned.']
    write_text_atomic(out_dir / 'report.md', '\n'.join(lines) + '\n')


def _refresh(out_dir, manifest):
    manifest['artifacts'] = [str(p.relative_to(out_dir)) for p in sorted(out_dir.rglob('*')) if p.is_file() and p.name not in {'manifest.json', 'C8.result.yaml', 'report.md'}]
    manifest['evidence'] = [{'id': 'sha256:' + _hash(out_dir / p), 'artifact': p} for p in manifest['artifacts']]
    write_json(out_dir / 'manifest.json', manifest)
    write_text_atomic(out_dir / 'C8.result.yaml', json.dumps({'task_id': 'C8', 'status': manifest['status'], 'run_id': manifest['run_id'], 'mode': manifest['mode'], 'configured_site': manifest['configured_site'], 'fixture_target': manifest['fixture_target'], 'stages': manifest['stages'], 'artifacts': manifest['artifacts'], 'limitations': manifest['limitations']}, sort_keys=False))


def analyze(*, config, fixture_dir: Path, out_dir: Path, run_id: str, discovery_input=None, authority_input=None, inference_task=None):
    config = deepcopy(config)
    fixture_dir = fixture_dir.resolve()
    own_dir = fixture_dir / 'own-site' if (fixture_dir / 'own-site').is_dir() else fixture_dir
    urls = read_url_list(own_dir / 'urls.txt')
    parsed = urlsplit(urls[0])
    fixture_target = f'{parsed.scheme}://{parsed.netloc}/'
    configured_site = config['site']['origin']
    # The bundled example config refers to its own fixture pack, not arbitrary packs.
    if Path(config.get('_config_path', '')).resolve() == DEFAULT_CONFIG.resolve() and fixture_dir != DEFAULT_FIXTURE_DIR.resolve():
        for key in ('competitor_urls_file', 'seed_queries_file', 'facts_file', 'gsc_export_file', 'geo_prompts_file', 'geo_observations_file'):
            config.pop(key, None)
    config['site']['origin'] = fixture_target
    result = run_pipeline(mode='fixture', out_dir=out_dir, run_id=run_id, config=config, fixture_root=fixture_dir)
    facts_path = resolve_path(config, config.get('facts_file')) or fixture_dir / 'facts.json'
    facts = read_json(facts_path).get('facts', []) if facts_path.is_file() else []
    write_json(out_dir / 'synthesis-input.json', {'opportunities': result['opportunities'], 'facts': facts})
    _synthesize(out_dir, result['opportunities'], facts)
    stages = {'discover': 'unavailable', 'fetch': 'completed', 'audit': 'completed', 'gap': 'completed',
              'authority': 'unavailable', 'geo': 'completed' if result.get('geo') else 'unavailable',
              'inference': 'unavailable', 'synthesis': 'partial'}
    if discovery_input:
        from seo_engine.discovery import discover
        discovery = discover(read_json(Path(discovery_input)), fixture_target)
        write_json(out_dir / 'discovery.json', discovery)
        stages['discover'] = discovery['status']
    if authority_input:
        from seo_engine.backlinks import build_report
        data = read_json(Path(authority_input))
        write_json(out_dir / 'authority.json', build_report(responses=data['responses'], execution_mode='fixture'))
        stages['authority'] = 'completed'
    if inference_task:
        from seo_engine.inference import write_packet, deterministic_fallback
        task = read_json(Path(inference_task))
        write_packet(out_dir / 'inference', task)
        write_json(out_dir / 'inference' / 'fallback.json', deterministic_fallback(task))
        stages['inference'] = 'pending_local_agent'
    inputs = {p.resolve() for p in fixture_dir.rglob('*') if p.is_file()}
    for value in [discovery_input, authority_input, inference_task, config.get('_config_path'), *[config.get(k) for k in ('seed_queries_file','facts_file','gsc_export_file','geo_prompts_file','geo_observations_file','competitor_urls_file')]]:
        if value:
            path = resolve_path(config, value)
            if path and path.is_file(): inputs.add(path.resolve())
    manifest = {'schema_version': 1, 'run_id': run_id, 'mode': 'fixture', 'status': 'partial',
                'configured_site': configured_site, 'fixture_target': fixture_target, 'stages': stages,
                'inputs': [{'path': str(p), 'sha256': _hash(p)} for p in sorted(inputs)],
                'config_sha256': hashlib.sha256(json.dumps({k:v for k,v in config.items() if not k.startswith('_')}, sort_keys=True).encode()).hexdigest(),
                'limitations': ['Fixture data is synthetic; absent imports are unavailable and local inference needs review.', 'Search rankings and demand are not measured; backlinks only reflect supplied evidence.']}
    _refresh(out_dir, manifest)
    _render(out_dir, manifest)
    manifest['artifacts'].append('report.md')
    manifest['evidence'].append({'id': 'sha256:' + _hash(out_dir / 'report.md'), 'artifact': 'report.md'})
    write_json(out_dir / 'manifest.json', manifest)
    return manifest


def record_resume(out_dir: Path, result: dict):
    """Regenerate deterministic synthesis using saved inputs; no provider calls."""
    manifest = read_json(out_dir / 'manifest.json')
    for item in manifest.get('inputs', []):
        path = Path(item['path'])
        if not path.is_file() or _hash(path) != item['sha256']:
            raise ConfigError('Cannot resume: an original input is missing or changed')
    saved = read_json(out_dir / 'synthesis-input.json')
    _synthesize(out_dir, saved['opportunities'], saved['facts'])
    manifest['stages']['inference'] = 'partial_review_required' if result.get('claims') else 'partial_no_claims'
    _refresh(out_dir, manifest)
    _render(out_dir, manifest, result)
    manifest['artifacts'].append('report.md')
    manifest['evidence'].append({'id': 'sha256:' + _hash(out_dir / 'report.md'), 'artifact': 'report.md'})
    write_json(out_dir / 'manifest.json', manifest)
