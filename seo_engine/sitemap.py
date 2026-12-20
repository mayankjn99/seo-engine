"""Sitemap parse. Topics are labeled sitemap_topic."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from typing import Any
from urllib.parse import urlparse


def parse_sitemap(xml_text: str, source_url: str | None = None) -> list[dict[str, Any]]:
    topics: list[dict[str, Any]] = []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return topics
    ns = ""
    if root.tag.startswith("{"):
        ns = root.tag.split("}")[0] + "}"
    for loc in root.findall(f".//{ns}loc"):
        if not loc.text:
            continue
        url = loc.text.strip()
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
    return topics


def sitemap_urls(xml_text: str) -> list[str]:
    return [item["url"] for item in parse_sitemap(xml_text)]
