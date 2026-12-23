"""Build cautious content briefs from the existing opportunity report."""
from __future__ import annotations


def build_content_plan(opportunities: dict, facts: list | None = None) -> dict:
    verified = [f for f in (facts or []) if isinstance(f, dict) and isinstance(f.get('id'), str) and isinstance(f.get('text'), str) and f['text'].strip()]
    briefs = []
    for item in opportunities.get('opportunities', []):
        evidence = [e for e in item.get('evidence', []) if e.get('id') and e.get('kind')]
        if item.get('status') != 'supported' or not evidence:
            continue
        briefs.append({'brief_id': 'brief-' + item['opportunity_id'], 'opportunity_id': item['opportunity_id'],
                       'title': item['title'], 'target': item.get('proposed_target'), 'evidence': evidence,
                       'intent_hypothesis': item.get('intent_hypothesis'),
                       'internal_links': item.get('internal_link_suggestions', []),
                       'outline': ['Explain the topic using verified facts', 'Answer relevant reader questions', 'Review next steps'],
                       'channel': 'Own website, subject to editorial review',
                       'claim_qa': 'Human must verify relevance and each claim against its source before publication.',
                       'status': 'needs_human_review'})
    # Topic labels are supplied evidence, not inferred search demand. Only sourced
    # facts can introduce an additional editorial topic.
    topics = {}
    for fact in verified:
        source = fact.get('source_url')
        if not isinstance(source, str) or not source.startswith(('https://', 'http://')):
            continue
        labels = fact.get('topics', [])
        if not isinstance(labels, list):
            continue
        for topic in labels:
            if isinstance(topic, str) and topic.strip():
                topics.setdefault(topic.strip(), []).append(fact)
    for index, (topic, topic_facts) in enumerate(topics.items(), 1):
        briefs.append({'brief_id': f'brief-fact-topic-{index:03d}', 'opportunity_id': None,
                       'title': topic, 'target': {'kind': 'editorial_hypothesis', 'topic': topic, 'url': None},
                       'evidence': [{'kind': 'supplied_fact', 'id': f['id'], 'source_url': f['source_url']} for f in topic_facts],
                       'intent_hypothesis': None, 'internal_links': [],
                       'outline': [f['text'] for f in topic_facts],
                       'channel': 'Own website, subject to editorial review',
                       'claim_qa': 'Check each supplied fact and source, topical relevance, and coverage before publication.',
                       'status': 'needs_human_review'})
    draft = None
    if topics:
        sections = [{'heading': topic, 'text': ' '.join(f['text'] for f in topic_facts),
                     'claims': [{'text': f['text'], 'fact_id': f['id'], 'source_url': f['source_url']} for f in topic_facts]}
                    for topic, topic_facts in topics.items()]
        draft = {'brief_id': next(b['brief_id'] for b in briefs if b['title'] == next(iter(topics))),
                 'title': next(iter(topics)), 'paragraphs': sections,
                 'completeness': 'candidate_article', 'status': 'needs_human_review',
                 'claim_qa': 'An editor must check each supplied claim, source, relevance and completeness before publication.'}
    elif verified and briefs:
        draft = {'brief_id': briefs[0]['brief_id'], 'title': briefs[0]['title'],
                 'paragraphs': [{'heading': 'Supplied facts', 'text': ' '.join(f['text'] for f in verified),
                                 'claims': [{'text': f['text'], 'fact_id': f['id']} for f in verified]}],
                 'completeness': 'partial', 'status': 'needs_human_review',
                 'claim_qa': 'Sources are unavailable; check every claim before publication.'}
    return {'artifact_type': 'content_plan', 'briefs': briefs, 'draft': draft,
            'limitations': ['Topics and facts are supplied by the operator, not independently verified.',
                            'Briefs are hypotheses; search demand and editorial value are not measured.',
                            'Draft requires human fact checking and editorial review before publication.']}
