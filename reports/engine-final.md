# A9 — Engine final report

- **Date:** 2026-12-19
- **Role:** seo-implementation-worker
- **Goal IDs:** E10, E11, E12, plus packaged scope E05–E09
- **Engine path:** `/Users/mayankjain/seo-engine`
- **Gudswap repository path:** to-be-supplied by the later Gudswap session
- **Mode:** fixture packaging and documentation. Live public-page checks were not authorized and were not run.
- **Runtime:** Homebrew Python 3.15.2

This report records actual A9 commands and outputs. It does not claim ranking, citation, traffic, or lead improvements. Phase B was not started. Gudswap was not modified.

## Packaging outputs

| Path | Role |
|---|---|
| `README.md` | Current engine usage plus governance links |
| `docs/usage.md` | Install, CLI, example config, fixture demo, troubleshooting, licenses, cost, approvals |
| `docs/integration/GUDSWAP-HANDOFF.md` | Downstream consumer contract |
| `docs/integration/operator-runbook.md` | Cadence and manual actions |
| `skills/seo-engine/SKILL.md` | Thin CLI invocation skill |
| `config/seo-engine.example.json` | Secret-free example config, unchanged |
| `docs/design/A9.result.yaml` | Worker result |

No REST or MCP surface was added. The A6 CLI remains the justified interface.

## Install verification

Fresh venv: `tmp/a9-install-check` with Python 3.15.2.

```bash
/opt/homebrew/bin/python3.15 -m venv tmp/a9-install-check
tmp/a9-install-check/bin/pip install -r requirements.txt
tmp/a9-install-check/bin/pip install -e .
tmp/a9-install-check/bin/seo-engine --help
tmp/a9-install-check/bin/seo-engine run --mode fixture --fixture-dir fixtures --out artifacts/runs/a9-fresh-run
```

Results:

- requirements install succeeded
- editable install succeeded; console script present
- `--help` exit 0
- fixture `run` exit 0; `artifacts/runs/a9-fresh-run/validation-record.json` contract checks pass; live-smoke `untested`

`/usr/bin/python3` 3.9.6 failed to import the package (`TypeError` on `int | None`). `python3.11` was not on PATH.

The pre-existing `.venv` first ran `PYTHONPATH=. .venv/bin/python -m seo_engine`. Its console script was absent. A sandbox `pip install -e .` into that venv failed with `Operation not permitted`. A later unsandboxed `.venv/bin/pip install -e .` succeeded and installed `.venv/bin/seo-engine`.

## Documented fixture commands

Working directory: `/Users/mayankjain/seo-engine`. Prefix: `PYTHONPATH=. .venv/bin/python -m seo_engine`. Classification: `mocked` unless noted.

| Command | Exit | Result |
|---|---|---|
| `--help` | 0 | Listed nine commands |
| `unittest discover -s tests -v` | 0 | `Ran 35 tests in 21.736s` / `OK` |
| `fetch --mode fixture --fixture-dir fixtures/own-site --out artifacts/runs/a9-demo-fetch` | 0 | Wrote `fetch-record.json`; 5 requested, 4 fetched, 1 robots skip |
| `extract --mode fixture --fixture-dir fixtures/competitors --urls fixtures/competitors/urls.txt --out artifacts/runs/a9-demo-extract` | 0 | Titles `Clothes donation guide`, `Textile recycling notes`; terms `extracted_page_term` |
| `audit --mode fixture --fixture-dir fixtures/own-site --out artifacts/runs/a9-demo-audit` | 0 | Unavailable: `field_cwv`, `schema_validation`, `url_inspection`, `index_census` |
| `access --mode fixture --gsc-export fixtures/gsc-export.json --out artifacts/runs/a9-demo-access` | 0 | Fixture GSC rows present and labeled fixture |
| `geo --mode fixture --geo-mode fixture --prompts fixtures/geo/prompts.json --observations fixtures/geo/observations.json --audit artifacts/runs/a9-demo-audit/audit-report.json --out artifacts/runs/a9-demo-geo` | 0 | `facts_in_text` pass for weekday hours and accepted items |
| `extract` own-site then `gap` and `opportunities` | 0 | Gap metrics null; opportunities cite evidence IDs |
| `run --mode fixture --fixture-dir fixtures --out artifacts/runs/a9-demo-run` | 0 | Pipeline plus `validation-record.json` |
| `validate --fixture-dir fixtures --out artifacts/runs/a9-demo-validate` | 0 | Contract checks 1–8 pass; live-smoke untested |

After the console script was installed, A9 reran the `docs/usage.md` command block with `.venv/bin/seo-engine` into `artifacts/runs/demo-*`. All of those commands exited 0. `demo-run` and `demo-validate` contract checks 1–8 passed; live-smoke stayed `untested`.

`artifacts/runs/a9-demo-run` lab metrics: LCP 2140 ms, INP 168 ms, CLS 0.03, `lab_metric`. Cost: paid API calls 0, credentialed calls 0, model download false.

Gap columns on that run: extracted terms 62, sitemap topics 5, seed hypotheses 4, fixture GSC rows 2, provider rank/volume absent. Rank, volume, and difficulty stayed null. Clusters remained first-word buckets.

## Refusal and error checks

| Command | Exit | Message |
|---|---|---|
| `audit --mode live_public` | 3 | Live public fetch requires `--approve-live-fetch` |
| `access --approve-paid` | 3 | Paid adapters are not implemented in the MVP |
| `geo --geo-mode authorized_provider` | 3 | Refused until a real adapter and approval exist |
| `audit --config fixtures/malformed-config.json` | 2 | `respect_robots must be true` |
| live fetch of `not-a-url` | 3 | Only http/https URLs are allowed |
| live fetch of `http://127.0.0.1/` | 3 | Private or loopback host refused |

## Secret review

- `config/seo-engine.example.json` contains environment variable names `GSC_CREDENTIALS_JSON` and `CRUX_API_KEY`, not secret values.
- Approvals in the example config are false.
- A9 docs do not include credentials, tokens, or private keys.
- Fixture GSC position `7.4` is labeled fixture data.

## Requirement status review

This review does not edit `docs/REQUIREMENTS.md`. Status values below are the ledger values read on 2026-12-19, plus A9 packaging notes.

| ID | Ledger status | A9 note |
|---|---|---|
| E01 | PASS | Research record reused. No new clone. |
| E02 | PASS | Community findings reused as constraints. |
| E03 | PASS | Commercial analysis reused. No proprietary copy. |
| E04 | PASS | A5 scope freeze reused. |
| E05 | PASS | Fixture extract/gap rerun. Terms stayed `extracted_page_term`. SERP discovery remains deferred. |
| E06 | PASS | Fixture audit rerun. Field CWV and schema validation remain unavailable. |
| E07 | PASS | Opportunity report cites evidence. Decay remains deferred. |
| E08 | PASS | Access register and fixture GSC adapter only. Collectors remain deferred. |
| E09 | PASS | Fixture/manual GEO log. Automated collector remains deferred. |
| E10 | IN_PROGRESS | A9 supplies usage docs, example config, fixture demo, troubleshooting, licenses, and CLI invocation. Independent review still required. |
| E11 | PASS | A8 validation report plus A9 fixture rerun. No outcome claims without evidence. |
| E12 | IN_PROGRESS | A9 handoff, runbook, and approval boundaries written. Independent review and orchestrator ledger update still required. |
| G01–G10 | NOT_STARTED | Deferred to Phase B. |
| N01 | NOT_STARTED | Deferred to Phase B. Design only. |

No mandatory engine requirement is newly failed by A9 fixture evidence. Deferred G/N items remain visible. E10 and E12 stay `IN_PROGRESS` until independent review and the orchestrator update.

Unresolved mandatory items that would block release: none identified in fixture packaging, pending independent review. Live-ready claims remain untested and are not release claims.

## Dependency and license list

From `NOTICE` and A9 install:

- jsonschema 4.26.0 MIT
- trafilatura 2.4.0 Apache-2.0
- extruct 0.18.0 BSD
- optional unused: keybert MIT, sentence-transformers Apache-2.0, playwright Apache-2.0, lighthouse Apache-2.0

## Cost and credentials

Default path needs no paid API and no login. Optional later needs, all approval-gated: live public fetch budget, GSC export, CrUX key, paid rank/backlink providers, embeddings model download.

## Gudswap consumption

A later session should follow `docs/integration/GUDSWAP-HANDOFF.md`:

- keep the engine at `/Users/mayankjain/seo-engine`
- supply the Gudswap repository path in that session
- pass site, region context, business facts, and reference URLs as files
- read JSON outputs
- rerun the fixture smoke check
- wait for separate Phase B authorization before live Gudswap fetches or code changes

## Limitations

- Fixture-only packaging. Live extraction quality is untested.
- Duplicate canonical tags are not flagged.
- Malformed HTML can pollute titles and leave empty main text.
- Term clusters are first-word buckets.
- Facts-in-text is a substring match.
- Robots-skipped pages keep empty `main_text`.
- Paid, credentialed, field, and automated GEO collectors remain unavailable.
- Gudswap facts, repo path, rankings, and citations are unverified here.
- No ranking, citation, traffic, or lead outcome is claimed.

## Next action

Independent review of A9 artifacts against the actual fixture outputs. After that review, STOP ENGINE RUN. Await separate B authorization. Do not deploy. Do not execute Phase B.
