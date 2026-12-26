"""Local MCP adapter consent, routing and SDK registration checks."""

import importlib.util
import sys
import unittest
from unittest.mock import patch

from seo_engine.errors import ConfigError, PolicyRefusal, ToolFailure
from seo_engine import mcp_server, remote


class MCPAdapterTests(unittest.TestCase):
    def test_consent_and_single_operation(self):
        payload = {"url": "https://example.com/", "max_pages": 1}
        with patch.dict(mcp_server.OPERATIONS, {"jev-free-audit": lambda value: {"received": value}}):
            with self.assertRaises(PolicyRefusal):
                mcp_server.run_operation("jev-free-audit", payload)
            self.assertEqual(mcp_server.run_operation("jev-free-audit", payload, True), {"received": payload})
            with self.assertRaises(PolicyRefusal):
                mcp_server.run_operation("check-content-claims", {"url": payload["url"], "claims": []}, True)

    def test_untrusted_fields_and_oversized_data_refused_before_network(self):
        with patch.object(remote, "request_analysis") as network:
            cases = [
                ("analyze", {"url": "https://example.com", "source_code": "secret"}),
                ("verify-seo-fixes", {"url": "https://example.com", "checks": [{"rule_id": "h1_missing", "eligible": True}]}),
                ("check-content-claims", {"url": "https://example.com", "claims": [{"id": "one", "code": "secret"}]}),
                ("analyze", {"url": "https://example.com", "business": "x" * (mcp_server.MAX_INPUT_BYTES + 1)}),
                ("analyze", {"url": "https://example.com", "business": object()}),
            ]
            for operation, payload in cases:
                with self.subTest(operation=operation, payload=tuple(payload)):
                    with self.assertRaises(ConfigError):
                        mcp_server.run_operation(operation, payload, True, True)
            with self.assertRaises(ConfigError):
                mcp_server.run_operation("unknown", {"url": "https://example.com"}, True)
            network.assert_not_called()

    def test_jev_response_cannot_masquerade_as_live_audit(self):
        with patch.object(remote, "request_operation", return_value={"mode": "fixture", "synthetic": True,
                "report": {"operation": "jev_free_audit", "status": "complete", "findings": []}}):
            with self.assertRaises(ToolFailure):
                remote.request_jev_free_audit({"url": "https://example.com"})


@unittest.skipUnless(importlib.util.find_spec("mcp"), "Install seo-engine[mcp] for SDK integration")
class MCPSDKTests(unittest.IsolatedAsyncioTestCase):
    async def test_one_registered_tool_routes_and_checks_consent(self):
        from mcp.server.mcpserver.exceptions import ToolError
        server = mcp_server.create_server()
        tools = await server.list_tools()
        self.assertEqual([tool.name for tool in tools], ["seo_engine"])
        payload = {"url": "https://example.com/", "max_pages": 1}
        with patch.dict(mcp_server.OPERATIONS, {"jev-free-audit": lambda value: {"report": {"target": value["url"]}}}):
            with self.assertRaises(ToolError):
                await server.call_tool("seo_engine", {"operation": "jev-free-audit", "payload": payload})
            allowed = await server.call_tool("seo_engine", {"operation": "jev-free-audit", "payload": payload,
                                                               "approve_live_fetch": True})
        self.assertFalse(allowed.is_error)
        self.assertEqual(allowed.structured_content["report"]["target"], payload["url"])

    async def test_stdio_protocol_exposes_tool_and_refuses_unapproved_fetch(self):
        from mcp import ClientSession
        from mcp.client.stdio import StdioServerParameters, stdio_client

        server = StdioServerParameters(command=sys.executable, args=["-m", "seo_engine.mcp_server"])
        async with stdio_client(server) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                tools = await session.list_tools()
                self.assertEqual([tool.name for tool in tools.tools], ["seo_engine"])
                denied = await session.call_tool("seo_engine", {"operation": "analyze",
                    "payload": {"url": "https://example.com/"}})
                self.assertTrue(denied.is_error)


if __name__ == "__main__":
    unittest.main()
