"""Turn supported existing opportunities into reviewable actions."""
from __future__ import annotations


def build_actions(opportunities: dict) -> dict:
    actions = []
    for item in opportunities.get('opportunities', []):
        evidence = [e for e in item.get('evidence', []) if e.get('id') and e.get('kind')]
        if item.get('status') != 'supported' or not evidence:
            continue
        target = item.get('proposed_target') or {}
        refresh = target.get('kind') == 'refresh'
        actions.append({'action_id': 'action-' + item['opportunity_id'], 'opportunity_id': item['opportunity_id'],
                        'title': item['title'], 'priority': 'high' if refresh else 'medium',
                        'priority_rationale': 'Existing page issue to inspect' if refresh else 'Evidence suggests a potential content gap; demand is not measured',
                        'evidence': evidence, 'target': target,
                        'validation': 'Inspect cited evidence and target; review changes with a human before publication.',
                        'status': 'proposed'})
    return {'artifact_type': 'actions', 'actions': actions,
            'limitations': ['Priorities are heuristic, not measured impact or rankings.', 'Recommendations require human review.'],
            'measurement_plan': [{'day': d, 'status': 'unavailable', 'reason': 'First-party post-publication measurements have not been supplied.', 'metrics': ['organic impressions', 'clicks', 'qualified enquiries']} for d in (7, 30, 60, 90)]}
