# Coding-agent MCP preview validation

Status: PASS for the local adapter and unchanged hosted API. Goal IDs: E07, E10, E11. Scope: one optional local stdio MCP tool routing to one existing hosted operation per call. No Gudswap repository writes, code upload, LLM key integration, publication, or new hosted MCP endpoint.

## Implementation and reuse

- Reused the official Python MCP SDK, pinned as an optional `mcp==2.4.1` dependency. No MCP protocol runtime was reimplemented.
- Reused the existing authenticated `seo_engine.remote` client and hosted API. Added a validator for the previously unavailable Jev free audit client route.
- Added local consent checks for live fetching and separate draft upload approval, a 16 KiB input limit, and an allowlist that rejects repository and caller eligibility fields before transmission. The hosted API still performs independent request validation.

## Verification

- Isolated Python 3.12 installation: `pip install -e '.[mcp]'` succeeded.
- MCP SDK tests: 5 passed, including a real stdio client handshake, one registered tool, consent refusal, and selected operation routing.
- Full regression suite: 160 tests passed, 2 skipped. The first restricted run could not bind the existing localhost socket test; the rerun with localhost access passed.
- Docker image built from the current source. Local health returned 200, unauthenticated protected POST returned 401, and authenticated capabilities returned the seven existing operations. Container memory after the Gudswap request was 73.94 MiB of a 512 MiB limit.
- One fresh bounded input to `POST /v1/jev-free-audit` for `https://www.gudswap.com/` with `max_pages: 1`: non-synthetic `live_public_keyless`, status `complete`, 1 page extracted, 2 requests used. Sampled finding IDs: `canonical_missing`, `thin_content`, `images_dimensions`, `faq_rich_result_limited`, `hsts_missing`, `security_headers`. These are heuristic observations from one raw-HTML page, not a site-wide verdict or evidence that unpublished changes failed.

## Limits

The deployed service's API token is not available in this workspace, so an authenticated MCP call through Render was not run. The actual stdio MCP protocol was tested with an unapproved request and the selected operation was tested against a controlled response. The Gudswap result came from the same Docker server image and existing authenticated HTTP endpoint using a local dummy token. The adapter runs in the coding agent's local environment; deploying the HTTP image does not create a hosted MCP endpoint. The coding agent must review source files locally and link any proposed code change to returned evidence.
