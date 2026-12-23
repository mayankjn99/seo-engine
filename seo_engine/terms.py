"""Term extraction. Fixture mode stubs embeddings. Live mode uses lexical n-grams."""

from __future__ import annotations

import re
import unicodedata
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

LEXICAL_MODEL = "lexical-ngram"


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
    if mode == "fixture":
        stub = True
    else:
        stub = False
    model_info = {
        "model_name": "fixture-stub" if stub else LEXICAL_MODEL,
        "model_revision": None,
        "keybert_ran": False,
        "stub": stub,
        "lexical": not stub,
    }
    if not term_cfg.get("enabled", True):
        return terms, model_info

    if stub:
        for phrase, score in _stub_keyphrases(main_text):
            add(phrase, "keybert", score, "fixture-stub")
        return terms, model_info

    heading_blob = " ".join(
        str(item.get("text") or "") for item in headings if isinstance(item, dict)
    )
    lexical_source = " ".join(part for part in (heading_blob, main_text) if part)
    for phrase, score in _lexical_ngrams(lexical_source):
        add(phrase, "main_text", score, LEXICAL_MODEL)
    return terms, model_info


def _stub_keyphrases(text: str, top_n: int = 8) -> list[tuple[str, float]]:
    return _lexical_ngrams(text, top_n=top_n)


def _lexical_ngrams(text: str, top_n: int = 8) -> list[tuple[str, float]]:
    normalized = unicodedata.normalize("NFKC", text or "").casefold()
    words = "".join(ch if unicodedata.category(ch)[0] in ("L", "M") else " " for ch in normalized)
    tokens = [tok for tok in words.split() if len(tok) >= 3]
    tokens = [tok for tok in tokens if tok not in STOPWORDS]
    counts = Counter(tokens)
    bigrams = Counter(zip(tokens, tokens[1:]))
    scored: list[tuple[str, float]] = []
    for (left, right), count in sorted(bigrams.items(), key=lambda item: (-item[1], item[0])):
        scored.append((f"{left} {right}", round(count / max(1, len(tokens) - 1), 4)))
        if len(scored) >= top_n:
            break
    if len(scored) < top_n:
        for word, count in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
            scored.append((word, round(count / max(1, len(tokens)), 4)))
            if len(scored) >= top_n * 2:
                break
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
