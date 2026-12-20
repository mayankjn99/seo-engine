# SEO Engine

Reusable, evidence-driven SEO and GEO (Generative Engine Optimization) toolkit. It audits an allowed site, extracts public competitor pages, produces provenance-separated gap and opportunity reports, and records access and GEO evidence. Fixture mode is the default. The engine does not crawl search engines, invent rankings, or call paid APIs.

Gudswap (`https://www.gudswap.com/`) is the first later consumer. It is not a hardcoded dependency. Phase B belongs to a separate Gudswap workspace and stays unauthorized until a Phase B prompt is supplied.

## Quick start

Python 3.11 or newer. The A9 verification run used Homebrew Python 3.15.2.

```bash
cd /Users/mayankjain/seo-engine
python3.15 -m venv .venv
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
