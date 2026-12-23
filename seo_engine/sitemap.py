"""Bounded sitemap parse and live membership. Topics are labeled sitemap_topic."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Callable
from urllib.parse import urljoin, urlparse

from seo_engine.cache import FileCache
from seo_engine.errors import PolicyRefusal
from seo_engine.fetch import MAX_TEXT_BYTES, fetch_public_text
from seo_engine.policy import assert_safe_fetch_url, sitemap_urls_from_robots

MAX_XML_BYTES = MAX_TEXT_BYTES
MAX_SITEMAP_DEPTH = 3
MAX_SITEMAP_FILES = 15
MAX_SITEMAP_URLS = 5000

_DOCTYPE = re.compile(r"<!DOCTYPE", re.IGNORECASE)
_ENTITY = re.compile(r"<!ENTITY", re.IGNORECASE)


def _reject_unsafe_xml(xml_text: str) -> str | None:
    if xml_text is None:
        return "empty_xml"
    encoded = xml_text.encode("utf-8")
    if len(encoded) > MAX_XML_BYTES:
        return "oversized_xml"
    if _DOCTYPE.search(xml_text) or _ENTITY.search(xml_text):
        return "xxe_or_dtd_rejected"
    if "\x00" in xml_text:
        return "malformed_xml"
    return None


def parse_sitemap_document(xml_text: str, source_url: str | None = None) -> dict[str, Any]:
    unsafe = _reject_unsafe_xml(xml_text)
    if unsafe:
        return {
            "ok": False,
            "kind": "rejected",
            "urls": [],
            "child_sitemaps": [],
            "topics": [],
            "error": unsafe,
            "source_url": source_url,
        }
    try:
        parser = ET.XMLParser()
        root = ET.fromstring(xml_text, parser=parser)
    except ET.ParseError:
        return {
            "ok": False,
            "kind": "malformed",
            "urls": [],
            "child_sitemaps": [],
            "topics": [],
            "error": "parse_error",
            "source_url": source_url,
        }
    ns = ""
    tag = root.tag
    if tag.startswith("{"):
        ns = tag.split("}")[0] + "}"
        tag = tag.split("}", 1)[1]
    local = tag.lower()
    urls: list[str] = []
    children: list[str] = []
    if local == "sitemapindex":
        for node in root.findall(f"{ns}sitemap"):
            loc = node.find(f"{ns}loc")
            if loc is not None and loc.text and loc.text.strip():
                children.append(loc.text.strip())
        kind = "sitemapindex"
    else:
        for loc in root.findall(f".//{ns}url/{ns}loc"):
            if loc.text and loc.text.strip():
                urls.append(loc.text.strip())
        if not urls:
            for loc in root.findall(f".//{ns}loc"):
                if loc.text and loc.text.strip():
                    urls.append(loc.text.strip())
        kind = "urlset" if local in {"urlset", "urlset".lower()} or urls else "unknown"
        if local == "sitemapindex":
            kind = "sitemapindex"
    topics = []
    for url in urls[:MAX_SITEMAP_URLS]:
        path = urlparse(url).path.strip("/") or "home"
        topic = path.replace("-", " ").replace("/", " ")
        topics.append(
            {
                "topic": topic,
                "source_sitemap_url": source_url,
                "data_class": "sitemap_topic",
                "url": url,
            }
        )
    return {
        "ok": True,
        "kind": kind,
        "urls": urls[:MAX_SITEMAP_URLS],
        "child_sitemaps": children[:MAX_SITEMAP_FILES],
        "topics": topics,
        "error": None,
        "source_url": source_url,
    }


def parse_sitemap(xml_text: str, source_url: str | None = None) -> list[dict[str, Any]]:
    parsed = parse_sitemap_document(xml_text, source_url=source_url)
    if not parsed.get("ok"):
        return []
    if parsed.get("kind") == "sitemapindex":
        return []
    return list(parsed.get("topics") or [])


def sitemap_urls(xml_text: str) -> list[str]:
    parsed = parse_sitemap_document(xml_text)
    if not parsed.get("ok") or parsed.get("kind") == "sitemapindex":
        return []
    return list(parsed.get("urls") or [])


def membership_for(url: str, sitemap_urls_known: set[str] | None) -> bool | None:
    if sitemap_urls_known is None:
        return None
    if url in sitemap_urls_known:
        return True
    stripped = url.rstrip("/")
    candidates = {item.rstrip("/") for item in sitemap_urls_known}
    if stripped in candidates:
        return True
    return False


def load_fixture_sitemap(xml_text: str | None, source_url: str | None = None) -> dict[str, Any]:
    if not xml_text:
        return {
            "known": False,
            "urls": None,
            "topics": [],
            "status": "missing",
            "error": "sitemap_missing",
            "source_urls": [],
        }
    parsed = parse_sitemap_document(xml_text, source_url=source_url)
    if not parsed.get("ok"):
        return {
            "known": False,
            "urls": None,
            "topics": [],
            "status": "rejected" if parsed.get("error") in {"xxe_or_dtd_rejected", "oversized_xml"} else "unparsed",
            "error": parsed.get("error"),
            "source_urls": [source_url] if source_url else [],
        }
    if parsed.get("kind") == "sitemapindex":
        # Fixture packs keep a single sitemap.xml. Nested fixture files are optional.
        return {
            "known": False,
            "urls": None,
            "topics": [],
            "status": "index_unexpanded",
            "error": "fixture_index_requires_children",
            "source_urls": [source_url] if source_url else [],
            "child_sitemaps": parsed.get("child_sitemaps") or [],
        }
    urls = set(parsed.get("urls") or [])
    return {
        "known": True,
        "urls": urls,
        "topics": parsed.get("topics") or [],
        "status": "parsed",
        "error": None,
        "source_urls": [source_url] if source_url else [],
    }


def discover_live_sitemap_seeds(origin: str, robots_text: str | None) -> list[str]:
    seeds = sitemap_urls_from_robots(robots_text)
    if origin:
        default = urljoin(origin if origin.endswith("/") else origin + "/", "sitemap.xml")
        if default not in seeds:
            seeds.append(default)
    safe: list[str] = []
    for item in seeds:
        try:
            assert_safe_fetch_url(item, resolve_dns=False)
        except PolicyRefusal:
            continue
        safe.append(item)
    return safe


FetchFn = Callable[..., dict[str, Any]]


def load_live_sitemap(
    *,
    origin: str,
    robots_text: str | None,
    user_agent: str,
    timeout: float,
    cache: FileCache | None = None,
    execution_mode: str = "live_public",
    fetch_fn: FetchFn | None = None,
    resolve_dns: bool = True,
) -> dict[str, Any]:
    getter = fetch_fn or fetch_public_text
    seeds = discover_live_sitemap_seeds(origin, robots_text)
    if not seeds:
        return {
            "known": False,
            "urls": None,
            "topics": [],
            "status": "unknown",
            "error": "no_safe_sitemap_url",
            "source_urls": [],
        }
    collected: set[str] = set()
    topics: list[dict[str, Any]] = []
    visited: set[str] = set()
    errors: list[str] = []
    files = 0

    def walk(sitemap_url: str, depth: int) -> None:
        nonlocal files
        if sitemap_url in visited:
            return
        if files >= MAX_SITEMAP_FILES or depth > MAX_SITEMAP_DEPTH:
            errors.append("sitemap_bound_exceeded")
            return
        visited.add(sitemap_url)
        try:
            assert_safe_fetch_url(sitemap_url, resolve_dns=False)
        except PolicyRefusal as exc:
            errors.append(f"unsafe_sitemap_url:{exc}")
            return
        xml_text = None
        if cache is not None:
            cached = cache.get(sitemap_url, "sitemap_xml", user_agent, execution_mode=execution_mode)
            if cached and isinstance(cached.get("xml"), str):
                xml_text = cached["xml"]
        if xml_text is None:
            result = getter(
                sitemap_url,
                user_agent=user_agent,
                timeout=timeout,
                max_bytes=MAX_XML_BYTES,
                resolve_dns=resolve_dns,
            )
            if not result.get("ok") or result.get("text") is None:
                errors.append(str(result.get("error") or "sitemap_fetch_failed"))
                return
            xml_text = result["text"]
            if cache is not None:
                cache.put(
                    sitemap_url,
                    "sitemap_xml",
                    user_agent,
                    {"xml": xml_text, "final_url": result.get("final_url")},
                    execution_mode=execution_mode,
                )
        files += 1
        parsed = parse_sitemap_document(xml_text, source_url=sitemap_url)
        if not parsed.get("ok"):
            errors.append(str(parsed.get("error") or "sitemap_parse_failed"))
            return
        if parsed.get("kind") == "sitemapindex":
            for child in parsed.get("child_sitemaps") or []:
                walk(child, depth + 1)
            return
        for item in parsed.get("urls") or []:
            if len(collected) >= MAX_SITEMAP_URLS:
                errors.append("sitemap_url_bound_exceeded")
                break
            collected.add(item)
        topics.extend(parsed.get("topics") or [])

    for seed in seeds:
        walk(seed, 0)
        if collected:
            break

    if collected:
        return {
            "known": True,
            "urls": collected,
            "topics": topics,
            "status": "parsed",
            "error": errors[0] if errors else None,
            "source_urls": list(visited),
        }
    return {
        "known": False,
        "urls": None,
        "topics": [],
        "status": "unknown",
        "error": errors[0] if errors else "sitemap_unavailable",
        "source_urls": list(visited),
    }


def expand_fixture_index(pack_dir: Path, xml_text: str, origin: str | None) -> dict[str, Any]:
    parsed = parse_sitemap_document(xml_text, source_url=(origin or "") + "sitemap.xml")
    if parsed.get("kind") != "sitemapindex":
        return load_fixture_sitemap(xml_text, source_url=(origin or "") + "sitemap.xml")
    collected: set[str] = set()
    topics: list[dict[str, Any]] = []
    for child in parsed.get("child_sitemaps") or []:
        name = Path(urlparse(child).path).name or "sitemap.xml"
        path = pack_dir / name
        if not path.is_file():
            return {
                "known": False,
                "urls": None,
                "topics": [],
                "status": "unknown",
                "error": "nested_sitemap_missing",
                "source_urls": [child],
            }
        child_xml = path.read_text(encoding="utf-8")
        child_parsed = parse_sitemap_document(child_xml, source_url=child)
        if not child_parsed.get("ok"):
            return {
                "known": False,
                "urls": None,
                "topics": [],
                "status": "unknown",
                "error": child_parsed.get("error"),
                "source_urls": [child],
            }
        collected.update(child_parsed.get("urls") or [])
        topics.extend(child_parsed.get("topics") or [])
    if not collected:
        return {
            "known": False,
            "urls": None,
            "topics": [],
            "status": "unknown",
            "error": "nested_sitemap_empty",
            "source_urls": list(parsed.get("child_sitemaps") or []),
        }
    return {
        "known": True,
        "urls": collected,
        "topics": topics,
        "status": "parsed",
        "error": None,
        "source_urls": list(parsed.get("child_sitemaps") or []),
    }
