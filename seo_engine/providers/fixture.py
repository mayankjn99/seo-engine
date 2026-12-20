"""Fixture pack reader. No network."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from seo_engine.errors import ConfigError
from seo_engine.io_util import read_json, read_text


class FixtureStore:
    def __init__(self, pack_dir: Path) -> None:
        self.pack_dir = pack_dir
        manifest_path = pack_dir / "manifest.json"
        if not manifest_path.is_file():
            raise ConfigError(f"Missing fixture manifest: {manifest_path}")
        self.manifest: dict[str, Any] = read_json(manifest_path)
        self.pages = {item["url"]: item for item in self.manifest.get("pages", [])}

    @property
    def origin(self) -> str | None:
        return self.manifest.get("origin")

    def robots_text(self) -> str | None:
        path = self.pack_dir / "robots.txt"
        if not path.is_file():
            return None
        return read_text(path)

    def sitemap_text(self) -> str | None:
        path = self.pack_dir / "sitemap.xml"
        if not path.is_file():
            return None
        return read_text(path)

    def lighthouse_json(self) -> dict[str, Any] | None:
        path = self.pack_dir / "lighthouse-mobile.json"
        if not path.is_file():
            return None
        return read_json(path)

    def page(self, url: str) -> dict[str, Any] | None:
        return self.pages.get(url)

    def html_for(self, url: str) -> str | None:
        page = self.page(url)
        if not page:
            return None
        file_name = page.get("file")
        if not file_name:
            return None
        path = self.pack_dir / file_name
        if not path.is_file():
            raise ConfigError(f"Missing fixture HTML for {url}: {path}")
        return read_text(path)
