"""Term extraction. Fixture mode stubs embeddings. Scores are extraction scores."""

from __future__ import annotations

import re
from collections import Counter
from typing import Any

STOPWORDS = {
    "the",
    "and",
    "for",
    "with",
    "that",
    "this",
    "from",
    "your",
    "you",
    "are",
    "was",
    "were",
    "have",
    "has",
    "not",
    "but",
    "our",
    "their",
    "into",
    "about",
    "page",
}


def extract_terms(
    *,
    title: str | None,
    headings: list[dict[str, Any]],
    main_text: str,
    mode: str,
    config: dict[str, Any],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    terms: list[dict[str, Any]] = []
    seen: set[str] = set()

    def add(text: str, source: str, score: float | None, model_name: str | None) -> None:
        phrase = " ".join(text.split()).strip()
        key = phrase.lower()
        if not phrase or key in seen:
            return
        seen.add(key)
        terms.append(
            {
                "text": phrase,
                "data_class": "extracted_page_term",
                "score": score,
                "model_name": model_name,
                "model_revision": None,
                "source": source,
            }
        )

    if title:
        add(title, "title", None, None)
    for heading in headings:
        add(heading.get("text") or "", "heading", None, None)

    term_cfg = config.get("term_extraction") or {}
    stub = mode == "fixture" or bool(term_cfg.get("fixture_stub_embeddings", True))
    model_info = {
        "model_name": "fixture-stub" if stub else term_cfg.get("model_id"),
        "model_revision": None,
        "keybert_ran": False,
        "stub": stub,
    }
    if not term_cfg.get("enabled", True):
        return terms, model_info

    if stub:
        for phrase, score in _stub_keyphrases(main_text):
            add(phrase, "keybert", score, "fixture-stub")
        return terms, model_info

    live_terms = _live_keybert(main_text, term_cfg)
    if live_terms is None:
        model_info["keybert_ran"] = False
        model_info["unavailable"] = "model_missing"
        return terms, model_info
    model_info["keybert_ran"] = True
    model_info["model_name"] = term_cfg.get("model_id")
    for phrase, score in live_terms:
        add(phrase, "keybert", score, str(term_cfg.get("model_id")))
    return terms, model_info


def _stub_keyphrases(text: str, top_n: int = 8) -> list[tuple[str, float]]:
    tokens = [tok.lower() for tok in re.findall(r"[A-Za-z][A-Za-z\-]{2,}", text or "")]
    tokens = [tok for tok in tokens if tok not in STOPWORDS]
    counts = Counter(tokens)
    bigrams = Counter(zip(tokens, tokens[1:]))
    scored: list[tuple[str, float]] = []
    for (left, right), count in bigrams.most_common(top_n):
        scored.append((f"{left} {right}", round(min(0.99, 0.35 + count * 0.1), 2)))
    if len(scored) < top_n:
        for word, count in counts.most_common(top_n):
            scored.append((word, round(min(0.9, 0.2 + count * 0.08), 2)))
    # Deterministic unique order
    unique: list[tuple[str, float]] = []
    seen: set[str] = set()
    for phrase, score in scored:
        if phrase in seen:
            continue
        seen.add(phrase)
        unique.append((phrase, score))
        if len(unique) >= top_n:
            break
    return unique


def _live_keybert(text: str, term_cfg: dict[str, Any]) -> list[tuple[str, float]] | None:
    try:
        from keybert import KeyBERT
    except ImportError:
        return None
    model_id = term_cfg.get("model_id") or "sentence-transformers/all-MiniLM-L6-v2"
    try:
        model = KeyBERT(model=model_id)
        pairs = model.extract_keywords(text or "", keyphrase_ngram_range=(1, 2), stop_words="english", top_n=8)
    except Exception:
        return None
    return [(str(phrase), float(score)) for phrase, score in pairs]
