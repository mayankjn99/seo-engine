"""Deterministic, explicitly hypothetical keyword intent labels."""

import re


def classify_intent(phrase: str, *, local_labels: tuple[str, ...] = ()) -> str:
    text = phrase.casefold()
    if re.search(r'\b(vs|versus|compare|comparison)\b', text):
        return 'comparison'
    if re.search(r'\b(official site|weekday hours|opening hours)\b', text):
        return 'navigational'
    if re.search(r'\b(order|request|book|buy)\b', text):
        return 'transactional'
    if re.search(r'\b(near me|bangalore|bengaluru|mysuru|mysore)\b', text) or any(label.casefold() in text for label in local_labels if label):
        return 'local_service'
    return 'informational'


def lexical_tfidf(documents: dict[str, str]) -> dict[str, dict[str, float]]:
    """Normalized term frequency times smoothed inverse document frequency."""
    import math
    from collections import Counter
    from seo_engine.terms import STOPWORDS
    import unicodedata

    counts = {}
    for url, text in sorted(documents.items()):
        normalized = unicodedata.normalize('NFKC', text).casefold()
        words = ''.join(ch if unicodedata.category(ch)[0] in ('L', 'M') else ' ' for ch in normalized)
        counts[url] = Counter(w for w in words.split() if len(w) >= 3 and w not in STOPWORDS)
    size = len(counts)
    frequency = Counter(term for document in counts.values() for term in document)
    return {url: {term: round(count / sum(document.values()) * (math.log((1 + size) / (1 + frequency[term])) + 1), 6)
                  for term, count in sorted(document.items())}
            for url, document in counts.items() if document}


def comparable_decay(rows: list[dict]) -> list[dict]:
    """Compare two explicit, non-overlapping equal-length periods with identical dimensions."""
    from datetime import date
    grouped = {}
    for row in rows:
        keys = ('query', 'page', 'property', 'country', 'device')
        if not all(row.get(k) for k in keys) or not row.get('start_date') or not row.get('end_date'):
            continue
        if row.get('clicks') is None or row.get('impressions') is None:
            continue
        try:
            start, end = date.fromisoformat(row['start_date']), date.fromisoformat(row['end_date'])
        except (ValueError, TypeError):
            continue
        if start > end:
            continue
        if row.get('date') and (row['date'] != row['start_date'] or row['date'] != row['end_date']):
            continue
        grouped.setdefault(tuple(row[k] for k in keys), []).append((start, end, row))
    result = []
    for key, periods in sorted(grouped.items()):
        periods.sort(key=lambda p: (p[0], p[1]))
        if len(periods) != 2:
            continue
        a, b = periods
        if a[1] >= b[0] or a[1] - a[0] != b[1] - b[0]:
            continue
        result.append({'dimensions': dict(zip(('query', 'page', 'property', 'country', 'device'), key)),
                       'earlier': [a[0].isoformat(), a[1].isoformat()], 'later': [b[0].isoformat(), b[1].isoformat()],
                       'clicks_change': b[2]['clicks'] - a[2]['clicks'],
                       'impressions_change': b[2]['impressions'] - a[2]['impressions']})
    return result
