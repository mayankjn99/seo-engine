"""Structured-data extraction. Output is extraction, not validation."""

from __future__ import annotations

import json
from typing import Any

from seo_engine.html_parse import parse_html

try:
    import extruct
except ImportError:  # pragma: no cover
    extruct = None


def extract_structured_data(html: str, url: str) -> dict[str, Any]:
    syntaxes: dict[str, Any] = {}
    tool_name = "extruct" if extruct is not None else "stdlib-jsonld"
    if extruct is not None:
        try:
            syntaxes = extruct.extract(html, base_url=url, errors="ignore", uniform=False)
        except Exception as exc:  # noqa: BLE001
            syntaxes = {"error": str(exc)}
    else:
        parsed = parse_html(html, url)
        blocks = []
        for raw in parsed.get("jsonld_blocks") or []:
            try:
                blocks.append(json.loads(raw))
            except json.JSONDecodeError:
                blocks.append({"unparsed": raw})
        syntaxes = {"json-ld": blocks}
    return {
        "url": url,
        "data_class": "extracted_structured_data",
        "syntaxes": _jsonable(syntaxes),
        "validation_status": "not_validated",
        "_tool": tool_name,
    }


def _jsonable(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(key): _jsonable(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_jsonable(item) for item in value]
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return str(value)
