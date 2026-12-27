# Owner dashboard preview — implementation record

Goal IDs: E06, E10, E11, E12. Status: PASS for implementation and local browser/API tests; live subscription inference awaits owner verification after deployment. This feature implements one public-page SEO remediation journey with optional OpenCode or one-time-key explanation and a human review decision. It does not edit code, publish content or add a multi-user billing system.

## Reuse and contract

- Reused the existing authenticated FastAPI server, Jev-derived `run_fix_plan`, public-page URL validation, bounded crawler and global concurrency slot. No new SEO crawler or agent runtime was built.
- Integrated the already deployed OpenCode 2.6.7 server through its [V2 session create and transient generate API](https://github.com/anomalyco/opencode/blob/v2.6.7/packages/protocol/src/groups/session.ts). The Python service reads `OPENCODE_BASE_URL` and `OPENCODE_PASSWORD` from its own environment; the browser does not receive them. V2 uses Basic-auth username `opencode` per the [official migration guide](https://opencode.ai/docs/migrate-v1).
- A connection check reads one OpenCode session metadata page without model inference. A run creates a session with all tools denied and invokes one transient `generate` request. One-time-key mode is a separate OpenAI-compatible Chat Completions request with a 320-token requested completion ceiling.
- Browser inputs cannot choose arbitrary AI hosts, upload code, pass client paths or override consent. Product and business text are explicitly public input. The AI response is labeled interpretation requiring review.

## Verification performed

- Focused dashboard tests: 7 passed. Covered unauthenticated refusal, malformed/private inputs, a one-page run and human review, OpenCode connection without model call, one transient generation, provider failure degradation, and one-time-key limits/secret omission.
- Full regression suite: 167 tests passed, 2 skipped.
- Real Chrome browser, local server, public Gudswap URL: owner unlock, product entry, one-page SEO-only run, three displayed tasks and approval for handoff succeeded; zero browser script errors. This run found six total candidate tasks in the page sample, of which the UI displayed the first three. No AI tokens were spent.
- Real Chrome browser, controlled OpenCode response: connection check, AI run, token/cost display and “request changes” succeeded; zero browser script errors. This was a mock response, not a live subscription call.
- Real Chrome mobile viewport at 390 pixels: no horizontal overflow; document width equaled viewport width.
- Installable wheel built; `app.js`, `index.html` and `style.css` were confirmed inside it.
- Local 512 MiB Docker runtime check using the previously built dependency image plus current source: `/app` 200, unauthenticated `/v1/ui/config` 401, authenticated config 200, one public Gudswap dashboard run complete with one page extracted and three displayed tasks. Memory after the request: 74.22 MiB / 512 MiB.

## Limits and deployment note

The normal local Dockerfile build was attempted twice and failed because package-index access inside a plain Docker Python image currently returns no `lxml` versions. The same existing dependency built in the previous image; an overlay using that validated dependency layer ran the new code successfully. The source Dockerfile was not changed. Render's own build result must be checked before the deployed dashboard is called live.

The TARS OpenCode service and Python preview have the required environment variable names, but their secret values and subscription model state were not read. Consequently, the live OpenCode model call cannot be claimed as tested here. The owner can check that step through `/app` after deployment. OpenCode's transient generate endpoint has no per-request output-token cap, so the one-call, short-prompt, 30-second bounds reduce exposure without guaranteeing a fixed token total. Review records are preview-only in process memory and clear on restart.
