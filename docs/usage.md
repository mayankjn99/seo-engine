# SEO Engine usage

Python 3.11+ CLI. Fixture mode is the default. Live fetch requires `--approve-live-fetch`. The engine does not crawl search engines or call paid APIs.

Verified engine path: `/Users/mayankjain/seo-engine`.

A9 verification date: 2026-12-19. Runtime: Homebrew Python 3.15.2.

## Setup

Use a Python 3.11 or newer interpreter. System `/usr/bin/python3` on the A9 host is 3.9.6 and fails with `TypeError: unsupported operand type(s) for |`. `python3.11` was not on PATH. A9 used `/opt/homebrew/bin/python3.15`.

```bash
cd /Users/mayankjain/seo-engine
python3.15 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/pip install -e .
.venv/bin/seo-engine --help
```

A9 recorded a fresh venv at `tmp/a9-install-check`:

- `pip install -r requirements.txt` succeeded
- `pip install -e .` succeeded and installed console script `seo-engine`
- `tmp/a9-install-check/bin/seo-engine --help` exited 0
- `tmp/a9-install-check/bin/seo-engine run --mode fixture --fixture-dir fixtures --out artifacts/runs/a9-fresh-run` exited 0

The pre-existing A7/A8 `.venv` first ran only the module form, because its console script was absent. After A9 ran `.venv/bin/pip install -e .`, `.venv/bin/seo-engine --help` exited 0. The documented fixture commands below were then rerun with that console script and all exited 0.

Fallback if the console script is absent:

```bash
export PYTHONPATH="$PWD"
.venv/bin/python -m seo_engine --help
```

`requires-python` is `>=3.11`. Direct pins: `jsonschema[format-nongpl]==4.26.0`, `trafilatura==2.4.0`, `extruct==0.18.0`. Full pin list: `requirements.txt`.

Optional extras, not installed on the A9 fixture path:

```bash
.venv/bin/pip install -e '.[terms]'    # keybert 0.9.0, sentence-transformers 6.3.0
.venv/bin/pip install -e '.[render]'   # playwright 1.66.1
```

Live KeyBERT needs a model download. That download is optional, contacts a model host, and stays unused until a later packet authorizes it. Fixture term extraction uses the `fixture-stub` model name.

## Example configuration

Secret-free example: `config/seo-engine.example.json`. Schema: `docs/design/schemas/run-config.schema.json`.

Rules:

- `respect_robots` must stay `true`
- `allow_private_networks` must stay `false`
- `keyllm_enabled` must stay `false`
- Credential fields are environment variable **names** only (`GSC_CREDENTIALS_JSON`, `CRUX_API_KEY`)
- Approvals default to `false`
- Fixture mode is the default
- No `.env` file is committed

The example site origin is `https://own.example.test/`. Copy the file before pointing it at a real site. Keep secrets out of the JSON.

## Commands

Default config is `config/seo-engine.example.json`. `--mode fixture` is the documented demo path.

```bash
.venv/bin/seo-engine fetch --mode fixture --fixture-dir fixtures/own-site --out artifacts/runs/demo-fetch
.venv/bin/seo-engine extract --mode fixture --fixture-dir fixtures/competitors --urls fixtures/competitors/urls.txt --out artifacts/runs/demo-extract
.venv/bin/seo-engine audit --mode fixture --fixture-dir fixtures/own-site --out artifacts/runs/demo-audit
.venv/bin/seo-engine access --mode fixture --gsc-export fixtures/gsc-export.json --out artifacts/runs/demo-access
.venv/bin/seo-engine geo --mode fixture --geo-mode fixture --prompts fixtures/geo/prompts.json --observations fixtures/geo/observations.json --audit artifacts/runs/demo-audit/audit-report.json --out artifacts/runs/demo-geo
.venv/bin/seo-engine extract --mode fixture --fixture-dir fixtures/own-site --urls fixtures/own-site/urls.txt --set-source own_site --out artifacts/runs/demo-extract-own
.venv/bin/seo-engine gap --own artifacts/runs/demo-extract-own/extraction-record.json --competitors artifacts/runs/demo-extract/extraction-record.json --seeds fixtures/seeds.txt --gsc fixtures/gsc-export.json --out artifacts/runs/demo-gap
.venv/bin/seo-engine opportunities --audit artifacts/runs/demo-audit/audit-report.json --gap artifacts/runs/demo-gap/gap-report.json --facts fixtures/facts.json --out artifacts/runs/demo-opportunities
.venv/bin/seo-engine run --mode fixture --fixture-dir fixtures --out artifacts/runs/demo-run
.venv/bin/seo-engine validate --fixture-dir fixtures --out artifacts/runs/demo-validate
```

`run` executes access → audit → extract → gap → opportunities → geo → validate.

A9 reran this exact block with `.venv/bin/seo-engine` after `pip install -e .`. Every command exited 0. `run` and `validate` wrote contract-passing `validation-record.json` files under `artifacts/runs/demo-run` and `artifacts/runs/demo-validate`.

If `seo-engine` is not on PATH, prefix with `PYTHONPATH=. .venv/bin/python -m seo_engine`.

Live form, only when a later packet authorizes a request budget:

```bash
.venv/bin/seo-engine extract \
  --mode live_public \
  --approve-live-fetch \
  --config config/seo-engine.example.json \
  --urls competitors.txt \
  --out artifacts/runs/live-extract
```

`--geo-mode manual` reads operator observation files. `--geo-mode authorized_provider` exits 3.

## Exit codes

| Code | Meaning |
|---|---|
| 0 | Success |
| 2 | Contract or config error |
| 3 | Policy refusal |
| 4 | Provider unavailable; artifacts still written |
| 5 | Tool or subprocess failure |

## Fixture demo

Fixture pack: `fixtures/`. Synthetic hosts only (`own.example.test`, `competitor.example.test`).

A9 ran the documented commands on 2026-12-19. Classification: `mocked` for fixture execution.

| Command | Output | Exit | Observed |
|---|---|---|---|
| `--help` | command list | 0 | `fetch`, `extract`, `audit`, `gap`, `opportunities`, `access`, `geo`, `validate`, `run` |
| `unittest discover -s tests -v` | 35 tests | 0 | `Ran 35 tests in 21.736s` / `OK` |
| `fetch` | `artifacts/runs/a9-demo-fetch/fetch-record.json` | 0 | 5 requested, 4 fetched, 1 robots skip |
| `extract` competitors | `artifacts/runs/a9-demo-extract/extraction-record.json` | 0 | titles `Clothes donation guide`, `Textile recycling notes`; terms `extracted_page_term` |
| `audit` | `artifacts/runs/a9-demo-audit/audit-report.json` | 0 | unavailable `field_cwv`, `schema_validation`, `url_inspection`, `index_census` |
| `access` | `artifacts/runs/a9-demo-access/access-register.json` | 0 | fixture GSC rows labeled `fixture: true` |
| `geo` | `artifacts/runs/a9-demo-geo/geo-prompt-log.json` | 0 | `facts_in_text` pass: weekday hours, accepted items |
| `gap` | `artifacts/runs/a9-demo-gap/gap-report.json` | 0 | rank/volume/difficulty stayed null |
| `opportunities` | `artifacts/runs/a9-demo-opportunities/opportunity-report.json` | 0 | rows cite audit issue IDs or gap row IDs |
| `run` | `artifacts/runs/a9-demo-run/` plus `validation-record.json` | 0 | pipeline plus validate |
| `validate` | `artifacts/runs/a9-demo-validate/validation-record.json` | 0 | contract checks 1–8 pass; live-smoke `untested` |

`run` lab metrics from fixture Lighthouse JSON: LCP 2140 ms, INP 168 ms, CLS 0.03, `data_class: lab_metric`. Cost block: `paid_api_calls: 0`, `credentialed_calls: 0`, `model_download: false`.

Default-fixture gap from `artifacts/runs/a9-demo-run/gap/gap-report.json`:

- `extracted_page_term` present, 62 items
- `sitemap_topic` present, 5 items
- `operator_seed_hypothesis` present, 4 items
- `gsc_query_row` present, 2 fixture items
- `provider_rank_or_volume` absent, `paid_provider_absent`
- clusters are first-word `term_cluster` buckets: clothes, donation, recycling, textile

Private fixture URL `https://own.example.test/private` stayed `skipped_robots` with empty `main_text`.

## Tests

```bash
PYTHONPATH=. .venv/bin/python -m unittest discover -s tests -v
```

A9 result: `Ran 35 tests in 21.736s` / `OK`. Classification: `mocked`.

## Troubleshooting

| Symptom | Cause | Action |
|---|---|---|
| `TypeError: unsupported operand type(s) for \|` | Interpreter older than 3.11 | Use Python 3.11+ (`python3.15` on the A9 host) |
| `ModuleNotFoundError: seo_engine` | Package not installed and `PYTHONPATH` unset | `pip install -e .` or `export PYTHONPATH="$PWD"` |
| `seo-engine: command not found` | Editable install skipped | `.venv/bin/pip install -e .` or use `python -m seo_engine` |
| Exit 2, `respect_robots must be true` | Config set `respect_robots: false` | Keep the example config rule |
| Exit 2, missing extract/audit JSON | `gap` or `opportunities` ran before inputs existed | Run extract/audit first, or use `run` |
| Exit 3, `Live public fetch requires --approve-live-fetch` | `--mode live_public` without approval | Stay on fixture mode, or obtain a later packet that authorizes live fetch |
| Exit 3, paid adapters refused | `--approve-paid` on MVP | Paid collectors are unimplemented; missing ranks stay unavailable |
| Exit 3, GEO `authorized_provider` refused | No approved collector | Use `--geo-mode fixture` or `--geo-mode manual` |
| Exit 3, loopback or `not-a-url` | SSRF / URL policy | Use public `http`/`https` URLs only |
| Exit 3, robots skip | `robots.txt` disallows the URL | Leave the skip; the engine does not fetch disallowed pages |
| Lab metrics missing on a live audit | Lighthouse binary absent | Fixture JSON still supplies lab rows; live lab metrics stay unavailable |
| GSC source `unavailable` after fixture export | Fixture path does not open a live GSC session | Treat fixture rows as demo data; live GSC needs later approval |
| urllib3 SOCKS `DependencyWarning` | Optional PySocks extra absent | Ignore for the fixture path; SOCKS proxies are unused |

A9 refusal checks:

```text
audit --mode live_public                  -> exit 3, Live public fetch requires --approve-live-fetch
access --approve-paid                     -> exit 3, Paid adapters are not implemented in the MVP
geo --geo-mode authorized_provider        -> exit 3, refused until a real adapter and approval exist
audit --config fixtures/malformed-config.json -> exit 2, respect_robots must be true
fetch --urls fixtures/benchmark/malformed-urls.txt --mode live_public --approve-live-fetch
                                          -> exit 3, Only http/https URLs are allowed: not-a-url
fetch http://127.0.0.1/                   -> exit 3, Private or loopback host refused
```

## Supported vs unsupported metrics

Supported on the fixture path:

- Fetch URL, retrieval time, robots status, cache flag
- Extracted title, headings, main text, links, `extracted_page_term` rows
- HTML audit issues, structured-data extraction (`validation_status: not_validated`)
- Lab LCP/INP/CLS from fixture Lighthouse JSON, labeled `lab_metric`
- Gap columns kept separate; seed queries labeled `operator_seed_hypothesis`
- Opportunity rows that cite audit issue IDs or gap row IDs
- Access register and fixture GSC rows labeled fixture
- GEO fixture/manual observations and estimates in separate arrays

Unsupported or unused unless a later packet authorizes them:

- `field_cwv`, `schema_validation`, `url_inspection`, `index_census`
- Live Lighthouse (binary unused on the A9 host)
- Live KeyBERT / MiniLM (packages not installed; fixture stub used)
- Playwright render (package not installed)
- Paid rank, paid backlinks, GSC login, automated GEO collector
- SERP competitor discovery

Missing metrics stay `null` and are listed in `unavailable`. Extracted page terms are not rankings or search-demand data.

## Dependencies and licenses

See [NOTICE](../NOTICE) and `requirements.txt`. License strings were read from PyPI metadata on 2026-12-19.

Installed fixture path:

| Package | Version | License |
|---|---|---|
| jsonschema | 4.26.0 | MIT |
| trafilatura | 2.4.0 | Apache-2.0 |
| extruct | 0.18.0 | BSD License (classifier) |

Optional, not installed in A9:

| Package | Version | License |
|---|---|---|
| keybert | 0.9.0 | MIT |
| sentence-transformers | 6.3.0 | Apache-2.0 |
| playwright | 1.66.1 | Apache-2.0 |
| lighthouse | 13.9.1 | Apache-2.0 (Node binary unused) |

Transitive pins are listed in `requirements.txt`. Do not commit `.venv/`.

## Cost and credentials

Default fixture execution needs no paid account and no credentials.

| Need | Default | Optional later | Cost note |
|---|---|---|---|
| Local Python packages | required | none | local compute |
| Public page fetch | unused in A9 | `--approve-live-fetch` | bounded request budget |
| Search Console export | fixture file | authorized export after approval | Google product; login not opened |
| CrUX / field CWV | unavailable | API key `CRUX_API_KEY` after approval | quota may need a key |
| Paid rank / volume / backlinks | unavailable | paid provider after approval | vendor prices are vendor claims; not purchased |
| GEO collector | unused | manual observations | no automated multi-provider collector |
| Embeddings model | fixture stub | `.[terms]` plus model download | first download contacts a model host |

A9 paid API calls: 0. Credentialed calls: 0. Model download: false.

## Actions that require approval

| Action | Gate |
|---|---|
| Fixture commands | none beyond local execution |
| Live public fetch | `--approve-live-fetch` and a packet that authorizes the budget |
| Credentialed import beyond a local file the operator already exported | `--approve-credentials` |
| Paid API | `--approve-paid`; MVP still refuses unimplemented adapters |
| GSC / GA4 / GBP / Bing login | explicit account-access approval |
| Model download for live KeyBERT | explicit approval |
| External publication, account creation, production deployment, manual network setup | explicit approval |
| Gudswap code, content publication, listing edits, deploy | Phase B authorization in the Gudswap workspace |

A9 grants none of those live, paid, credentialed, publication, or Phase B approvals.
