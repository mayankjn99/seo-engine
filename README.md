# SEO Engine

Reusable, evidence-driven SEO and GEO (Generative Engine Optimization) toolkit. It audits an allowed site, extracts public competitor pages, produces provenance-separated gap and opportunity reports, and records access and GEO evidence. Fixture mode is the default. The engine does not crawl search engines, invent rankings, or call paid APIs.

Gudswap (`https://www.gudswap.com/`) is the first later consumer. It is not a hardcoded dependency. Phase B belongs to a separate Gudswap workspace and stays unauthorized until a Phase B prompt is supplied.

## Owner dashboard preview

Open `/app` on the hosted Python server to run one bounded public-page remediation analysis, review offline keyword phrase candidates extracted by the vendored Claude SEO module, optionally add one keyless public web search in OpenCode mode, request one AI research note through an authorized OpenCode server or a one-time API key, and record a human review decision. The dashboard uses the existing `SEO_ENGINE_API_TOKEN` for owner access; it does not change customer code or publish content. Phrases have no measured volume or ranking data. Each report includes an evaluation trace and can be downloaded after human review. See the [dashboard setup and test guide](docs/integration/OWNER-DASHBOARD.md).

## Install

Python 3.11 or newer. Alpha package version: `0.1.0a1`. License: MIT.

From a source checkout:

```bash
python3 -m venv .venv
.venv/bin/pip install -U pip
.venv/bin/pip install -e .
.venv/bin/seo-engine --help
.venv/bin/seo-engine run --mode fixture --out artifacts/runs/demo-run
```

From a built wheel, outside the checkout:

```bash
python3 -m venv .venv
.venv/bin/pip install seo_engine-0.1.0a1-py3-none-any.whl
.venv/bin/seo-engine --help
.venv/bin/seo-engine run --mode fixture --out artifacts/runs/demo-run
```

Uninstall:

```bash
.venv/bin/pip uninstall -y seo-engine
```

The installed CLI uses packaged fixtures, schemas, and the example config. It does not need the source tree or a specific working directory for those defaults. Source checkouts keep the original repo-root defaults so existing local consumers stay compatible.

## Hosted analysis for coding agents

P0 adds bounded live public website analysis through an authenticated hosted API. For deployments that expose `POST /v1/analyze`, configure `SEO_ENGINE_API_TOKEN` in your environment and run:

```bash
seo-engine remote https://example.com/ --region Bengaluru --max-pages 3 --approve-live-fetch
```

The existing local `analyze` command is unchanged. Hosted reports are structured evidence, not guaranteed SEO outcomes. For setup, limitations and the Cursor/Codex skill, see [hosted agent quickstart](docs/integration/HOSTED-AGENT.md). The optional [local MCP adapter](docs/integration/LOCAL-MCP.md) exposes the hosted operations as one coding-agent tool; no separate LLM key is required when the coding agent performs the final synthesis.

### Free Jev SEO rule audit

`POST /v1/jev-free-audit` is a separate authenticated operation. Send a public
`url` and optional `max_pages` (1–5, default 3), using the same bearer token as
`/v1/analyze`. This operation runs only the MIT-licensed Jev SEO page parser
and deterministic rules over the server's bounded, robots-aware raw-HTML fetch.
It does not call Jev, PageSpeed, DataForSEO or an LLM, and needs no provider key.
The response includes page evidence, applicable findings and explicit unavailable
checks. A `complete` status means the bounded sample was extracted; it does not
mean the full site or all Jev rules were assessed. Unavailable probes are never
counted as passing rules. The original Jev source revision and license are in
`NOTICE` and `licenses/jev-seo-MIT.txt`.

The owner dashboard at `/app` has a separate optional **TypeSafe Jev key** field.
With per-run approval, it sends one bounded public page sample to TypeSafe for
typed page-quality judgments. This is independent of the keyless endpoint and
of the OpenCode/LLM connection. The key is used only for that request and is
not stored or included in the report. See the
[dashboard guide](docs/integration/OWNER-DASHBOARD.md) for scope and limits.

### SEO remediation tasks for coding agents

`POST /v1/seo-remediation` accepts the same `url` and `max_pages` inputs as
`/v1/jev-free-audit`. It runs the keyless page audit and returns fix tasks with
observed URLs, rule evidence, source citations, code search hints and
verification steps. It does not run `/v1/analyze`, generate content, upload a
repository or edit website code. File paths require local code inspection, so
each task starts as `needs_local_code_review`.

An authorized coding agent can run `seo-engine remediation <url>
--approve-live-fetch --format json` and follow
[`skills/seo-engine-remediation/SKILL.md`](skills/seo-engine-remediation/SKILL.md)
to inspect the local website repository, reject false positives, make targeted
changes and run local checks. Client site deployment and publication remain
separate decisions.

### Content evidence for coding-agent drafts

`POST /v1/content-packet` is a separate authenticated operation. It accepts
`url`, optional `max_pages` (1–5) and optional `channels` from `article`,
`linkedin`, `reddit` and `instagram` (default: article). It fetches only the
bounded public site sample, returns source-cited page briefs and marks thin or
unavailable pages. It does not run the SEO audit, Jev rules, ranking providers
or LLM inference. `drafts_generated: false` is intentional: the coding agent
uses its own model access to write original drafts from this packet.

Run `seo-engine content <url> --channel article --channel reddit
--approve-live-fetch` and follow
[`skills/seo-engine-content/SKILL.md`](skills/seo-engine-content/SKILL.md).
The agent must flag unconfirmed business claims and obtain human review before
publication. A brief is an editorial topic hypothesis, not measured demand.

### Fresh SEO fix verification

`POST /v1/verify-seo-fixes` accepts a public `url`, `max_pages` (1–5) and 1–8
supported rule checks. It re-runs only the bounded Jev page audit and reports
`still_observed`, `not_observed_in_sample` or `unassessed` for each requested
rule. It ignores caller claims that a fix succeeded. `complete` means the
requested checks were assessed, not that they passed. A missing finding in a
three-page sample is not proof of a site-wide fix or ranking gain.

Coding agents can run `seo-engine verify-fixes <url> --rule canonical_missing
--rule h1_missing --approve-live-fetch`. The supported rule list is shown by
`seo-engine verify-fixes --help`.

### Draft claim checking

`POST /v1/check-content-claims` accepts a draft and 1–8 cited claims from up
to three public pages on the target site. It re-fetches those pages through the
same bounded, robots-aware transport, checks whether each exact evidence quote
appears in extracted text, and flags draft numbers not mapped to supplied
claims. A matching quote is not proof that the claim is true or that a
paraphrase is supported. Every result remains `review_required`, and no content
is published. The response does not echo the draft.

The CLI can send a local JSON input file with `seo-engine check-claims --input
draft-claims.json --approve-live-fetch --approve-draft-upload`. The second
approval flag makes transmission of draft text to the trusted hosted service
explicit. Keep secrets and private customer data out of the input file.

## Compatibility

| Surface | Status |
|---|---|
| CLI commands and flags | Existing local commands unchanged; new `remote` command for hosted analysis |
| JSON schemas | Unchanged |
| Fixture mode default | Unchanged |
| Phase B local checkout at the original engine path | Not modified by this release branch |
| REST API | Optional `server` extra; authenticated fixture audit and bounded live analysis on P0-enabled deployments |

## Limitations

| Area | Limitation |
|---|---|
| Live fetch | Implemented, untested; requires `--approve-live-fetch` |
| Rankings / volume / backlinks | Unavailable on the default path |
| Field Core Web Vitals | Unavailable; fixture lab metrics only |
| KeyBERT / Playwright / Lighthouse | Optional or external; not installed by the core package |
| GEO | Fixture or manual logs only; no automated collector |
| Hosted API | Bounded public HTML analysis on P0-enabled deployments; no live LLM inference, ranking metrics or client source access |

## Quick start

Python 3.11 or newer. The A9 verification run used Homebrew Python 3.15.2.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/pip install -e .
.venv/bin/seo-engine --help
.venv/bin/seo-engine run --mode fixture --fixture-dir fixtures --out artifacts/runs/demo-run
```

If the console script is absent, use:

```bash
export PYTHONPATH="$PWD"
.venv/bin/python -m seo_engine --help
```

Full install, CLI, fixture demo, troubleshooting, licenses, and approval boundaries: [docs/usage.md](docs/usage.md).

A later Gudswap session should start from [docs/integration/GUDSWAP-HANDOFF.md](docs/integration/GUDSWAP-HANDOFF.md). Operator cadence and manual actions: [docs/integration/operator-runbook.md](docs/integration/operator-runbook.md).

## What the engine produces

| Artifact | Role |
|---|---|
| `audit-report.json` | Own-site HTML audit, structured-data extraction, lab metrics when fixture Lighthouse JSON exists |
| `extraction-record.json` | Public page title, headings, text, links, and `extracted_page_term` rows |
| `gap-report.json` | Separate columns for page terms, sitemap topics, seed hypotheses, GSC rows, and provider rank/volume |
| `opportunity-report.json` | Evidence-cited content opportunities for human review |
| `access-register.json` | Which first-party, paid, hosted, and manual sources were available |
| `geo-prompt-log.json` | Fixture or manual GEO observations kept separate from estimates |
| `validation-record.json` | Fixture contract checks and rerun stability |

Missing metrics stay `null` and are listed in `unavailable`. Extracted page terms are not rankings or search-demand data.

## Governance

The authoritative brief is [GOALS.md](GOALS.md). Requirement IDs `E01`–`E12`, `G01`–`G10` and `N01` are traced in [docs/REQUIREMENTS.md](docs/REQUIREMENTS.md).

| Path | Role |
|---|---|
| [GOALS.md](GOALS.md) | Authoritative project brief and scope contract |
| [AGENTS.md](AGENTS.md) | Repository-wide agent rules |
| [docs/CODING_GUIDELINES.md](docs/CODING_GUIDELINES.md) | Engineering, data, integration, testing and security standards |
| [docs/ROADMAP.md](docs/ROADMAP.md) | Phases A0–A9, downstream Phase B, inputs, outputs and exit gates |
| [docs/REQUIREMENTS.md](docs/REQUIREMENTS.md) | Traceability matrix for every requirement ID |
| [docs/STATUS.md](docs/STATUS.md) | Actual repository state and next step |
| [docs/DECISIONS.md](docs/DECISIONS.md) | Decision log |
| [docs/workflow/](docs/workflow/) | Orchestration procedure, packets, result contract and execution ledger |
| [.cursor/skills/seo-workflow/SKILL.md](.cursor/skills/seo-workflow/SKILL.md) | Parent-session workflow skill |
| [.cursor/agents/](.cursor/agents/) | Research worker, implementation worker and independent reviewer |
| [docs/usage.md](docs/usage.md) | Install, CLI, fixtures, troubleshooting |
| [docs/integration/GUDSWAP-HANDOFF.md](docs/integration/GUDSWAP-HANDOFF.md) | Downstream consumer contract |
| [NOTICE](NOTICE) | Third-party license notices |

## Current status

Phase **A9** (portable documentation and downstream handoff) is complete. See [docs/STATUS.md](docs/STATUS.md). Phase B remains unauthorized.

Do not modify or deploy Gudswap from this repository. Do not start Phase B from this engine track.

## Approval boundaries

These actions still require explicit approval:

- Live public fetch (`--approve-live-fetch`)
- Credentialed account access (`--approve-credentials`)
- Paid APIs (`--approve-paid`; MVP adapters still refuse)
- External publication, account creation, production deployment, and manual network setup
- Gudswap code or site changes (Phase B only)
