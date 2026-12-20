"""Repository and packaged-data path helpers."""

from __future__ import annotations

from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent
_CHECKOUT_ROOT = PACKAGE_DIR.parent
_PACKAGED_ROOT = PACKAGE_DIR / "resources"


def is_source_checkout() -> bool:
    return (_CHECKOUT_ROOT / "docs" / "design" / "schemas").is_dir() and (
        _CHECKOUT_ROOT / "fixtures"
    ).is_dir()


CHECKOUT = is_source_checkout()
REPO_ROOT = _CHECKOUT_ROOT if CHECKOUT else Path.cwd()
SCHEMA_DIR = (
    _CHECKOUT_ROOT / "docs" / "design" / "schemas" if CHECKOUT else _PACKAGED_ROOT / "schemas"
)
DEFAULT_CONFIG = (
    _CHECKOUT_ROOT / "config" / "seo-engine.example.json"
    if CHECKOUT
    else _PACKAGED_ROOT / "config" / "seo-engine.example.json"
)
DEFAULT_FIXTURE_DIR = _CHECKOUT_ROOT / "fixtures" if CHECKOUT else _PACKAGED_ROOT / "fixtures"


def default_run_dir(run_id: str) -> Path:
    if CHECKOUT:
        return _CHECKOUT_ROOT / "artifacts" / "runs" / run_id
    return Path.cwd() / "artifacts" / "runs" / run_id


def resolve_configured_path(value: str) -> Path:
    path = Path(value)
    if path.is_absolute():
        return path
    if CHECKOUT:
        return (_CHECKOUT_ROOT / path).resolve()
    packaged = _PACKAGED_ROOT / path
    if packaged.exists():
        return packaged.resolve()
    return (Path.cwd() / path).resolve()
