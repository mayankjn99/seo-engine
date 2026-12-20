"""Local file cache for live fetches. Fixture mode does not use this cache."""

from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path
from typing import Any


class FileCache:
    def __init__(self, cache_dir: Path, ttl_seconds: int = 86400, enabled: bool = True) -> None:
        self.cache_dir = cache_dir
        self.ttl_seconds = ttl_seconds
        self.enabled = enabled
        if enabled:
            self.cache_dir.mkdir(parents=True, exist_ok=True)

    def _key(self, url: str, render_mode: str, user_agent: str) -> str:
        raw = f"{url}|{render_mode}|{user_agent}".encode("utf-8")
        return hashlib.sha256(raw).hexdigest()

    def get(self, url: str, render_mode: str, user_agent: str) -> dict[str, Any] | None:
        if not self.enabled:
            return None
        path = self.cache_dir / f"{self._key(url, render_mode, user_agent)}.json"
        if not path.is_file():
            return None
        payload = json.loads(path.read_text(encoding="utf-8"))
        stored_at = float(payload.get("stored_at") or 0)
        if time.time() - stored_at > self.ttl_seconds:
            return None
        return payload

    def put(self, url: str, render_mode: str, user_agent: str, payload: dict[str, Any]) -> Path:
        path = self.cache_dir / f"{self._key(url, render_mode, user_agent)}.json"
        if not self.enabled:
            return path
        record = dict(payload)
        record["stored_at"] = time.time()
        path.write_text(json.dumps(record), encoding="utf-8")
        html = payload.get("html")
        if isinstance(html, str):
            html_path = path.with_suffix(".html")
            html_path.write_text(html, encoding="utf-8")
            return html_path
        return path
