"""Repository path helpers."""

from __future__ import annotations

from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent
REPO_ROOT = PACKAGE_DIR.parent
SCHEMA_DIR = REPO_ROOT / "docs" / "design" / "schemas"
DEFAULT_CONFIG = REPO_ROOT / "config" / "seo-engine.example.json"
DEFAULT_FIXTURE_DIR = REPO_ROOT / "fixtures"
