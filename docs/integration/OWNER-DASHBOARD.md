# Owner dashboard preview

This is one human-controlled journey, not a multi-tenant product or a general agent runtime. Goal IDs: E06, E10, E11, E12. The current server serves `/app` and redirects `/` there. A browser supplies the existing `SEO_ENGINE_API_TOKEN` to unlock the page. The token stays in that tab's session storage; lock the page or close the tab to clear it. Use HTTPS in deployment. The dashboard does not implement paid customer subscriptions or separate user accounts.

## First journey

1. Enter a product name, public site URL, optional public business description and region.
2. Choose **OpenCode subscription**, **one-time API key**, or **no AI**. For OpenCode, click **Check connection**. If sign-in is required, click **Sign in with ChatGPT**, open the displayed authorization link, enter its one-time code, then click **I authorized it · Check sign-in**. Click **Check connection** again if needed, and choose a model from the list. These checks do not make a model generation call.
3. Approve the bounded public fetch and, if AI is enabled, sharing the short finding summary and product details with the chosen AI service. One-time key mode also requires explicit approval for one potentially billable API request.
4. Run one page through the existing SEO remediation operation. The UI shows at most three observed tasks, their rule IDs, URLs, dates, validation steps, coverage and limitations. The server makes at most one AI generation call when tasks exist. An AI failure does not discard the SEO evidence.
5. Approve the result for a coding-agent handoff or request changes, leave feedback and download the JSON report. Review does not edit code, deploy, publish or verify a business claim.

The run limit is **one public page, three displayed actions, one AI generation request, no automatic retries**. OpenCode receives at most 4,500 prompt characters and no source files or skills. It uses a new session with all tool permissions denied and the transient `/api/session/{id}/generate` endpoint. OpenCode's API does not expose a per-call output-token cap for this endpoint; the dashboard's 30-second provider timeout and one-call limit reduce exposure but are not a guaranteed token or cost ceiling. Check provider usage after the test. One-time key mode requests 320 maximum completion tokens from its OpenAI-compatible endpoint. A short prompt and output limit do not guarantee a fixed bill.

## OpenCode subscription connection

The Python server reads `OPENCODE_BASE_URL` and `OPENCODE_PASSWORD` from its own environment. The base URL must be a trusted HTTPS origin reachable from Render. OpenCode V2's Basic-auth username is `opencode`; `OPENCODE_USERNAME` is ignored. The dashboard starts OpenCode's `chatgpt-headless` Codex device-code OAuth method and shows only its authorization URL, one-time code instructions and safe status. The resulting credential remains in OpenCode. The dashboard never asks for the ChatGPT password or OAuth tokens and never reads OpenCode's credential endpoint. It exposes only model IDs and names from the model catalog, pins the chosen OpenAI model on a restricted session, confirms that session selection, and reports that model, token usage and cost when available. A server connection alone does not prove the model can answer; the first bounded run does.

The current TARS instance is on Render's Free plan. Its local OpenCode sign-in can disappear after spin-down, restart or redeploy. Sign in again when the dashboard shows no subscription model. This preview accepts that temporary behavior; it does not claim durable subscription login.

The adapter follows the [OpenCode V2 HTTP API](https://opencode.ai/docs/build/api), [provider sign-in guidance](https://opencode.ai/docs/cli/providers/), and [server authentication guidance](https://opencode.ai/docs/cli/web/) (retrieved 2027-01-01). OpenCode's session `generate` endpoint produces transient text and reports tokens and cost without mutating the session history. The server creates a restricted session first; no coding agent or repository tools are launched. [Render's Free plan documentation](https://render.com/docs/free) describes its ephemeral filesystem (retrieved 2027-01-01).

## One-time key connection

One-time key mode defaults to the OpenAI Chat Completions HTTPS endpoint. The operator can configure a different compatible endpoint using `SEO_ENGINE_BYOK_URL`, a default model using `SEO_ENGINE_BYOK_MODEL`, and `SEO_ENGINE_BYOK_TOKEN_FIELD=max_tokens` if the chosen provider does not accept the default `max_completion_tokens` field. The user enters a model ID and API key in the dashboard for that run. The key is sent only to the Python server, then to that configured provider endpoint; it is not stored, logged, reflected in the report or sent to OpenCode. The endpoint is chosen by the server operator, never by an untrusted browser input. Provider billing and model availability depend on the owner's account. The initial live test can use OpenCode subscription mode with no one-time key.

## Limits and testing

- Analysis routes remain bearer-token protected. The static login page contains no token or private data. The page uses same-origin scripts/styles and renders external results as text, with a restrictive content security policy.
- Preview review decisions are held only in server memory for the most recent 20 runs. A restart or Render redeploy clears them. Download the report for a durable copy. Product details and reports are not stored in a database.
- The dashboard does not upload code, infer file paths, change a website, prove a fix, measure rankings or publish content. OpenCode's explanation is interpretation, not source evidence.
- To smoke test: open `/app`, unlock with the existing SEO Engine token, complete the device-code sign-in, choose an OpenAI model, enter a public URL, approve the two disclosures, run, inspect evidence, model and token usage, then approve or request changes. If model access fails, the SEO task report remains available and explains the AI failure.
