"""HTML helpers using lxml (Trafilatura dependency) with a stdlib fallback."""

from __future__ import annotations

import hashlib
import re
from html.parser import HTMLParser
from typing import Any
from urllib.parse import urljoin, urlparse

try:
    from lxml import html as lxml_html
except ImportError:  # pragma: no cover - lxml is installed with trafilatura
    lxml_html = None


class _StdlibCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title_parts: list[str] = []
        self.in_title = False
        self.in_script = False
        self.in_style = False
        self.headings: list[dict[str, Any]] = []
        self.current_heading: int | None = None
        self.heading_parts: list[str] = []
        self.links: list[dict[str, str | None]] = []
        self.current_href: str | None = None
        self.link_parts: list[str] = []
        self.meta: dict[str, str] = {}
        self.canonical: str | None = None
        self.robots_meta: str | None = None
        self.text_parts: list[str] = []
        self.jsonld_blocks: list[str] = []
        self.in_jsonld = False
        self.jsonld_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr = {key.lower(): (value or "") for key, value in attrs}
        if tag == "title":
            self.in_title = True
        if tag in {"script", "style"}:
            self.in_script = tag == "script"
            self.in_style = tag == "style"
            if tag == "script" and attr.get("type", "").lower() == "application/ld+json":
                self.in_jsonld = True
                self.jsonld_parts = []
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.current_heading = int(tag[1])
            self.heading_parts = []
        if tag == "a" and attr.get("href"):
            self.current_href = attr["href"]
            self.link_parts = []
        if tag == "meta":
            name = (attr.get("name") or attr.get("property") or "").lower()
            if name:
                self.meta[name] = attr.get("content", "")
            if name == "robots":
                self.robots_meta = attr.get("content", "")
        if tag == "link" and attr.get("rel", "").lower() == "canonical":
            self.canonical = attr.get("href") or None

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False
        if tag == "script":
            if self.in_jsonld:
                self.jsonld_blocks.append("".join(self.jsonld_parts))
            self.in_jsonld = False
            self.in_script = False
        if tag == "style":
            self.in_style = False
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"} and self.current_heading:
            text = " ".join("".join(self.heading_parts).split())
            if text:
                self.headings.append({"level": self.current_heading, "text": text})
            self.current_heading = None
        if tag == "a" and self.current_href is not None:
            self.links.append({"href": self.current_href, "text": " ".join("".join(self.link_parts).split()) or None})
            self.current_href = None

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)
        if self.current_heading:
            self.heading_parts.append(data)
        if self.current_href is not None:
            self.link_parts.append(data)
        if self.in_jsonld:
            self.jsonld_parts.append(data)
        if not self.in_script and not self.in_style and not self.in_title:
            stripped = data.strip()
            if stripped:
                self.text_parts.append(stripped)


def parse_html(html: str, base_url: str) -> dict[str, Any]:
    if lxml_html is not None:
        return _parse_lxml(html, base_url)
    return _parse_stdlib(html, base_url)


def _classify_link(href: str, base_url: str) -> str:
    absolute = urljoin(base_url, href)
    base_host = urlparse(base_url).hostname
    link_host = urlparse(absolute).hostname
    if not link_host:
        return "unknown"
    if base_host and link_host == base_host:
        return "internal"
    return "external"


def _parse_lxml(html: str, base_url: str) -> dict[str, Any]:
    document = lxml_html.fromstring(html)
    title_nodes = document.xpath("//title/text()")
    title = " ".join(part.strip() for part in title_nodes if part.strip()) or None
    description = None
    robots_meta = None
    for meta in document.xpath("//meta"):
        name = (meta.get("name") or meta.get("property") or "").lower()
        content = meta.get("content")
        if name == "description" and content:
            description = content
        if name == "robots" and content:
            robots_meta = content
    canonical = None
    for link in document.xpath("//link"):
        rel = (link.get("rel") or "").lower()
        if "canonical" in rel.split() and link.get("href"):
            canonical = urljoin(base_url, link.get("href"))
            break
    headings = []
    for level in range(1, 7):
        for node in document.xpath(f"//h{level}"):
            text = " ".join(node.text_content().split())
            if text:
                headings.append({"level": level, "text": text})
    headings.sort(key=lambda item: item["level"])
    # Preserve document order
    ordered = []
    for node in document.xpath("//h1|//h2|//h3|//h4|//h5|//h6"):
        text = " ".join(node.text_content().split())
        if text:
            ordered.append({"level": int(node.tag[1]), "text": text})
    links = []
    for node in document.xpath("//a[@href]"):
        href = node.get("href") or ""
        if href.startswith(("mailto:", "tel:", "javascript:")):
            continue
        absolute = urljoin(base_url, href)
        links.append(
            {
                "href": absolute,
                "text": " ".join(node.text_content().split()) or None,
                "kind": _classify_link(href, base_url),
            }
        )
    jsonld = []
    for node in document.xpath('//script[@type="application/ld+json"]'):
        if node.text:
            jsonld.append(node.text)
    body_text = " ".join(document.xpath("//body//text()[normalize-space()]"))
    body_text = re.sub(r"\s+", " ", body_text).strip()
    return {
        "title": title,
        "meta_description": description,
        "canonical": canonical,
        "robots_meta": robots_meta,
        "headings": ordered or headings,
        "links": links,
        "jsonld_blocks": jsonld,
        "visible_text": body_text,
    }


def _parse_stdlib(html: str, base_url: str) -> dict[str, Any]:
    collector = _StdlibCollector()
    collector.feed(html)
    links = []
    for item in collector.links:
        href = item["href"] or ""
        if href.startswith(("mailto:", "tel:", "javascript:")):
            continue
        links.append(
            {
                "href": urljoin(base_url, href),
                "text": item["text"],
                "kind": _classify_link(href, base_url),
            }
        )
    canonical = urljoin(base_url, collector.canonical) if collector.canonical else None
    return {
        "title": " ".join("".join(collector.title_parts).split()) or None,
        "meta_description": collector.meta.get("description"),
        "canonical": canonical,
        "robots_meta": collector.robots_meta,
        "headings": collector.headings,
        "links": links,
        "jsonld_blocks": collector.jsonld_blocks,
        "visible_text": " ".join(collector.text_parts),
    }


def duplication_hash(text: str) -> str:
    normalized = re.sub(r"\s+", " ", text or "").strip().lower()
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()
