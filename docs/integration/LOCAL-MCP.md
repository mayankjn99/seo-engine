# Local coding-agent MCP adapter

The optional `seo-engine-mcp` command runs a local stdio MCP server. It exposes one tool, `seo_engine`, which selects exactly one existing hosted operation per call. The adapter uses the official [Python MCP SDK](https://github.com/modelcontextprotocol/python-sdk) pinned to 2.4.1 (checked 2026-12-26). It adds no HTTP route to Render. The hosted API still performs URL, policy, and request validation.

## Install and connect

From a verified SEO Engine source checkout, use Python 3.11+ and an isolated environment:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[mcp]'
```

Configure the coding agent's MCP client to launch the absolute path to `.venv/bin/seo-engine-mcp` with stdio. Give that process `SEO_ENGINE_API_TOKEN` through the agent's local secret configuration. `SEO_ENGINE_BASE_URL` is optional and defaults to `https://seo-engine-preview.onrender.com`; if set, it must be a trusted HTTPS origin. Never put the token in tool arguments or a repository file. The agent's existing model performs any synthesis using its own context; this adapter does not accept an LLM API key.

Example client configuration (replace the executable path with your environment's absolute path):

```json
{
  "mcpServers": {
    "seo-engine": {
      "command": "/absolute/path/to/.venv/bin/seo-engine-mcp",
      "env": {
        "SEO_ENGINE_API_TOKEN": "configure-in-your-agent-secret-store"
      }
    }
  }
}
```

The token value above is a placeholder; use a secret store if the client supports it. Client configuration formats vary. A local coding agent can read its own repository and correlate source files with the returned website evidence. The MCP tool accepts no repository path or source-code fields, and it does not upload code. Keep any optional `business` context public. The `check-content-claims` operation does upload the supplied draft to the trusted hosted service after separate approval.

## Tool use

Call `seo_engine` with `operation`, `payload`, and `approve_live_fetch: true` after the operator authorizes the bounded public fetch. Choose one of:

| Operation | Payload fields | What it returns |
|---|---|---|
| `analyze` | `url`; optional `region`, `business`, `competitors`, `max_pages` | Bounded live website analysis and actions |
| `jev-free-audit` | `url`; optional `max_pages` | Selected free Jev raw-HTML audit findings |
| `seo-remediation` | `url`; optional `max_pages` | Evidence-linked fix tasks and code search hints |
| `content-packet` | `url`; optional `max_pages`, `channels` | Evidence-backed briefs and draft tasks |
| `verify-seo-fixes` | `url`, `checks`; optional `max_pages` | Fresh status of selected SEO rules |
| `check-content-claims` | `url`, `draft`, `claims` | Quote presence checks; truth remains unverified |

`check-content-claims` additionally requires `approve_draft_upload: true`. Its output always requires human review before publication. `verify-seo-fixes` checks current public page evidence, not whether unpublished code changes will work. Each response contains coverage and limitations. The adapter makes no automatic retries, code edits, publishing actions, or LLM calls.

The adapter rejects unsupported fields and inputs over 16 KiB before sending a request. The hosted service independently checks page limits, public URL eligibility, claim structure, and access policy. An unavailable status means the requested sample could not be assessed; it is not a successful SEO outcome.
