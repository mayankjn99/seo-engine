"""Local stdio MCP adapter for one bounded hosted SEO Engine operation per call."""

from __future__ import annotations

import json
from typing import Any

from seo_engine.errors import ConfigError, EngineError, PolicyRefusal
from seo_engine import remote


OPERATIONS = {
    "analyze": remote.request_analysis,
    "jev-free-audit": remote.request_jev_free_audit,
    "seo-remediation": remote.request_remediation,
    "content-packet": remote.request_content_packet,
    "verify-seo-fixes": remote.request_fix_verification,
    "check-content-claims": remote.request_claim_check,
}
MAX_INPUT_BYTES = 16 * 1024
INPUT_FIELDS = {
    "analyze": {"url", "region", "business", "competitors", "max_pages"},
    "jev-free-audit": {"url", "max_pages"},
    "seo-remediation": {"url", "max_pages"},
    "content-packet": {"url", "max_pages", "channels"},
    "verify-seo-fixes": {"url", "max_pages", "checks"},
    "check-content-claims": {"url", "draft", "claims"},
}


def run_operation(
    operation: str,
    payload: dict[str, Any],
    approve_live_fetch: bool = False,
    approve_draft_upload: bool = False,
) -> dict[str, Any]:
    """Validate local consent and forward a single request to the existing API."""
    if operation not in OPERATIONS:
        raise ConfigError("Unsupported SEO Engine operation")
    if type(payload) is not dict:
        raise ConfigError("SEO Engine payload must be a JSON object")
    if set(payload) - INPUT_FIELDS[operation]:
        raise ConfigError("SEO Engine payload has unsupported fields")
    if operation == "verify-seo-fixes" and (not isinstance(payload.get("checks"), list) or
            any(type(item) is not dict or set(item) - {"rule_id", "page_url"} for item in payload["checks"])):
        raise ConfigError("Fix checks have unsupported fields")
    if operation == "check-content-claims" and (not isinstance(payload.get("claims"), list) or
            any(type(item) is not dict or set(item) - {"id", "text", "source_url", "quote"} for item in payload["claims"])):
        raise ConfigError("Content claims have unsupported fields")
    try:
        size = len(json.dumps(payload, ensure_ascii=True).encode("utf-8"))
    except (TypeError, ValueError):
        raise ConfigError("SEO Engine payload must contain JSON values") from None
    if size > MAX_INPUT_BYTES:
        raise ConfigError("SEO Engine payload exceeds 16 KiB")
    if approve_live_fetch is not True:
        raise PolicyRefusal("Approve a bounded public website fetch before calling SEO Engine")
    if operation == "check-content-claims" and approve_draft_upload is not True:
        raise PolicyRefusal("Approve uploading the draft to the trusted hosted service")
    return OPERATIONS[operation](payload)


def create_server() -> Any:
    try:
        from mcp.server import MCPServer
        from mcp.server.mcpserver.exceptions import ToolError
    except ImportError:
        raise ConfigError("Install the optional MCP extra: pip install 'seo-engine[mcp]'") from None

    server = MCPServer("seo-engine", instructions=(
        "Choose one operation per call. Use only public website URLs and approved public context. "
        "Inspect returned evidence and limitations before proposing changes. "
        "Repository code stays local to the coding agent. Never treat a content claim check as factual verification."
    ))

    @server.tool(name="seo_engine", description=(
        "Run one hosted SEO operation: analyze, jev-free-audit, seo-remediation, "
        "content-packet, verify-seo-fixes, or check-content-claims. "
        "Set approve_live_fetch only after operator approval. "
        "Claim checking additionally requires approve_draft_upload."
    ))
    def seo_engine(
        operation: str,
        payload: dict[str, Any],
        approve_live_fetch: bool = False,
        approve_draft_upload: bool = False,
    ) -> dict[str, Any]:
        try:
            return run_operation(operation, payload, approve_live_fetch, approve_draft_upload)
        except EngineError as exc:
            raise ToolError(str(exc)) from None

    return server


def main() -> None:
    """Launch the local MCP server over stdio; no hosted MCP port is opened."""
    create_server().run(transport="stdio")


if __name__ == "__main__":
    main()
