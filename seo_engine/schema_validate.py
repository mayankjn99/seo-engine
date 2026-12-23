"""JSON Schema validation against docs/design/schemas."""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError
from referencing import Registry, Resource
from referencing.jsonschema import DRAFT202012

from seo_engine.errors import ContractError
from seo_engine.paths import SCHEMA_DIR


@lru_cache(maxsize=1)
def _registry() -> Registry:
    registry = Registry()
    for path in sorted(SCHEMA_DIR.glob("*.json")):
        contents = json.loads(path.read_text(encoding="utf-8"))
        resource = Resource.from_contents(contents, default_specification=DRAFT202012)
        schema_id = contents.get("$id")
        if schema_id:
            registry = registry.with_resource(schema_id, resource)
        registry = registry.with_resource(path.name, resource)
        registry = registry.with_resource(path.as_uri(), resource)
    return registry


def load_schema(name: str) -> dict[str, Any]:
    path = SCHEMA_DIR / name
    if not path.is_file():
        raise ContractError(f"Schema not found: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def validate_instance(instance: Any, schema_name: str) -> None:
    schema = load_schema(schema_name)
    validator = Draft202012Validator(
        schema,
        registry=_registry(),
        format_checker=Draft202012Validator.FORMAT_CHECKER,
    )
    errors = sorted(validator.iter_errors(instance), key=lambda err: list(err.path))
    if errors:
        first = errors[0]
        location = "/".join(str(part) for part in first.path) or "<root>"
        raise ContractError(f"{schema_name} validation failed at {location}: {first.message}")


def validate_file(path: Path, schema_name: str) -> None:
    instance = json.loads(path.read_text(encoding="utf-8"))
    validate_instance(instance, schema_name)


def validate_jsonl(path: Path, schema_name: str) -> int:
    count = 0
    for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if not line:
            continue
        try:
            instance = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ContractError(f"{path} line {line_no} is not JSON: {exc}") from exc
        try:
            validate_instance(instance, schema_name)
        except ContractError as exc:
            raise ContractError(f"{path} line {line_no}: {exc}") from exc
        count += 1
    return count


def format_validation_error(error: ValidationError) -> str:
    location = "/".join(str(part) for part in error.path) or "<root>"
    return f"{location}: {error.message}"
