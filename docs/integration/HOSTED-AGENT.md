# Hosted SEO Engine — coding-agent quickstart

P0 is a bounded public website analysis API and a lightweight CLI client. It uses the coding agent's existing local code context and reasoning. No separate LLM key, client repository upload, or database is needed. The optional [local MCP adapter](LOCAL-MCP.md) now provides the same hosted operations through one coding-agent tool. The client does not implement fixes or publish content automatically.

## Install and configure once

Requires Python 3.11+ and a deployed service exposing `POST /v1/analyze`. If the service still exposes only the fixture audit, the client will report that live analysis is unavailable. Install only from a verified revision that contains the hosted client; the following source-checkout commands leave the website's dependencies untouched:

```sh
# Run in a verified SEO Engine checkout, not the website's repository.
python3 -m venv .venv
.venv/bin/pip install -e .
.venv/bin/seo-engine remote --help
```

No dependencies are needed for the thin source-checkout client alternative: run `python -m seo_engine.remote --help` from the checkout. For normal use in another workspace, put the installed `seo-engine` executable on PATH or call its absolute path. Do not install over the client's existing environment if it would change dependencies.

Set `SEO_ENGINE_API_TOKEN` in your local shell or approved secret manager. Use the token configured for your trusted server; never put it in a command argument, prompt, committed `.env`, or repository configuration. Set `SEO_ENGINE_BASE_URL` if the service is not the default `https://seo-engine-preview.onrender.com`; it must be a trusted HTTPS origin.

## Analyze a site

After approving read-only live fetching, substitute your own target and optional context:

```sh
seo-engine remote https://example.com/ --region Bengaluru \
  --business 'Public business description' \
  --competitor https://example.org/ \
  --max-pages 3 --approve-live-fetch
```

Omit optional region, business or competitor arguments if unknown. `--competitor` can be repeated up to three times. `--max-pages` accepts 1–5 and defaults to 3. The server may stop earlier due to robots restrictions, retrieval failures or resource limits. URLs must use HTTP(S) and contain no userinfo, query or fragment. No private/internal addresses. Supply only URLs and business context suitable for sharing with the hosted service. No raw source files are transmitted.

Default output is a JSON analysis report with provenance, coverage, stage status, evidence-backed actions and explicit unavailable data. To see just the action summary, use `--format markdown` instead; this is a deterministic formatter, not an LLM-generated report. Keep `--format json` for complete task input to an existing coding agent. A report may be partial because some data cannot be collected automatically. Success means the returned report is usable, not that all SEO metrics are available or rankings will improve. The native agent uses the report to synthesize actual local codebase recommendations and original content proposals.

Exit codes: `0` complete or partial report (JSON/Markdown on stdout); `2` invalid input/configuration; `3` missing approval or authentication refused; `4` service/data unavailable (including a report whose status is `unavailable`, printed to stdout when returned); `5` server/response failure. An old fixture-only deployment gives exit 4 rather than pretending live analysis succeeded. The client never automatically retries or follows redirects.

## Use from Cursor or Codex

Use [`skills/seo-engine-hosted/SKILL.md`](../../skills/seo-engine-hosted/SKILL.md) as a reusable agent skill. Copy that single file into a project skill location recognized by your coding agent (for example `.cursor/skills/seo-engine-hosted/SKILL.md` for Cursor or `.agents/skills/seo-engine-hosted/SKILL.md` for Codex), or reference the file directly in your agent instructions. Configure the CLI/token independently in the client workspace and ask:

> Run the hosted SEO Engine skill for my public website URL and target region. Fetch the bounded analysis after my approval. Compare the live evidence against this repository, and return a prioritized report with real file paths, evidence URLs and dates, proposed fixes, content opportunities and verification steps. Keep unsupported claims labeled and do not edit or deploy anything until I approve.

The agent should use the native codebase inspection and reasoning already available in that session. Do not upload the repository or pass an LLM key to the engine. The CLI skill works without MCP; the optional local adapter is documented separately. A standalone LLM-backed Markdown writer is outside this milestone. Source paths and code-specific findings come from the local coding agent, not the remote service.
