"""Local file cache for live fetches. Fixture mode does not use this cache."""

from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path
from typing import Any


class FileCache:
    def __init__(
        self,
        cache_dir: Path,
        ttl_seconds: int = 86400,
        enabled: bool = True,
        execution_mode: str = "live_public",
    ) -> None:
        self.cache_dir = cache_dir
        self.ttl_seconds = ttl_seconds
        self.enabled = enabled
        self.execution_mode = execution_mode
        if enabled:
            self.cache_dir.mkdir(parents=True, exist_ok=True)

    def _key(self, url: str, render_mode: str, user_agent: str, execution_mode: str | None = None) -> str:
        mode = execution_mode or self.execution_mode
        raw = f"{mode}|{url}|{render_mode}|{user_agent}".encode("utf-8")
        return hashlib.sha256(raw).hexdigest()

    def get(
        self,
        url: str,
        render_mode: str,
        user_agent: str,
        execution_mode: str | None = None,
    ) -> dict[str, Any] | None:
        if not self.enabled:
            return None
        mode = execution_mode or self.execution_mode
        if mode == "fixture":
            return None
        path = self.cache_dir / f"{self._key(url, render_mode, user_agent, mode)}.json"
        if not path.is_file():
            return None
        payload = json.loads(path.read_text(encoding="utf-8"))
        stored_mode = payload.get("execution_mode")
        if stored_mode and stored_mode != mode:
            return None
        stored_at = float(payload.get("stored_at") or 0)
        if time.time() - stored_at > self.ttl_seconds:
            return None
        return payload

    def put(
        self,
        url: str,
        render_mode: str,
        user_agent: str,
        payload: dict[str, Any],
        execution_mode: str | None = None,
    ) -> Path:
        mode = execution_mode or self.execution_mode
        path = self.cache_dir / f"{self._key(url, render_mode, user_agent, mode)}.json"
        if not self.enabled or mode == "fixture":
            return path
        record = dict(payload)
        record["stored_at"] = time.time()
        record["execution_mode"] = mode
        path.write_text(json.dumps(record), encoding="utf-8")
        html = payload.get("html")
        xml_text = payload.get("xml")
        if isinstance(html, str):
            html_path = path.with_suffix(".html")
            html_path.write_text(html, encoding="utf-8")
            return html_path
        if isinstance(xml_text, str):
            xml_path = path.with_suffix(".xml")
            xml_path.write_text(xml_text, encoding="utf-8")
            return xml_path
        return path
