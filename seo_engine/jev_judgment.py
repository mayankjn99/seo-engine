"""One optional TypeSafe Jev judgment over the already audited public page."""
from __future__ import annotations

from jevseo.jev import Jev, page_questions, page_state


QUESTION_IDS = ("page_type", "intent", "helpfulness", "specificity", "citable", "trust", "title_fit", "meta_fit")


def judge_page(pages: list[dict], *, api_key: str, business: str) -> dict:
    """Send bounded observed evidence in one request; no new website fetch."""
    result = {"status": "unavailable", "source": {"project": "AgriciDaniel/jev-seo",
              "mode": "typesafe_page_judgment", "model_requested": "jev-latest"},
              "page_url": None, "judgments": {}, "rubrics": {}, "requests_attempted": 0,
              "usage": {}, "message": "No auditable page text was available for Jev."}
    page = next((p for p in pages[:1] if p.get("status") == 200 and p.get("text_excerpt")), None)
    if not page:
        return result
    result["page_url"] = page["url"]
    bounded_page = {"url": page["url"], "title": (page.get("title") or "")[:160],
                    "meta_description": (page.get("meta_description") or "")[:300],
                    "h1": [(value or "")[:180] for value in (page.get("h1") or [])[:1]],
                    "text_excerpt": (page.get("text_excerpt") or "")[:600],
                    "word_count": page.get("word_count")}
    questions = {key: value for key, value in page_questions(bounded_page).items() if key in QUESTION_IDS}
    state = page_state(bounded_page, {"name": bounded_page["title"], "homepage_summary": business[:300]})
    client = Jev(0.01, log=lambda _: None, api_key=api_key)
    answers = client.ask(state, questions)
    result["requests_attempted"] = client.ledger["attempted"]
    result["usage"] = {key: client.ledger[key] for key in ("input_tokens", "output_tokens", "model_returned")}
    if answers is None:
        result["message"] = (client.ledger["errors"][:1] or ["Jev request was not completed"])[0]
        return result
    result["status"] = "complete"
    result["message"] = "Typed Jev judgments require human review; they are not observed rankings."
    result["judgments"] = answers
    result["rubrics"] = {key: questions[key]["criteria"] for key in questions}
    return result
