# Gudswap handoff

This file is sufficient for a fresh Gudswap session to consume the engine. It does not authorize Phase B. Do not copy engine internals into the Gudswap repository. Invoke the CLI from the engine path and read JSON outputs.

- **Handoff date:** 2026-12-19
- **Engine path (verified):** `/Users/mayankjain/seo-engine`
- **Gudswap repository path:** to-be-supplied by the later Gudswap session. This workspace does not record a verified Gudswap checkout path.
- **Gudswap site (brief only):** `https://www.gudswap.com/`
- **Phase B status:** not started. Separate authorization required.
- **Interface:** CLI plus JSON files. No REST port, no MCP tools, no engine daemon.

The engine does not read the Gudswap application repository. The Gudswap session supplies inputs and consumes reports.

## What to read first

1. This handoff
2. [docs/usage.md](../usage.md)
3. [docs/integration/operator-runbook.md](operator-runbook.md)
4. [reports/engine-final.md](../../reports/engine-final.md)
5. [reports/engine-validation.md](../../reports/engine-validation.md)

Skip A2–A8 history unless a later packet names a specific artifact.

## How the Gudswap repo consumes tools

Keep the engine at `/Users/mayankjain/seo-engine`. From the Gudswap workspace:

1. Confirm the Gudswap repository path in that later session. Do not guess it here.
2. Install or reuse the engine venv using [docs/usage.md](../usage.md).
3. Run the fixture smoke check below before any live work.
4. After Phase B is authorized, prepare operator input files in the Gudswap workspace.
5. Invoke `/Users/mayankjain/seo-engine/.venv/bin/seo-engine` or `python -m seo_engine` with `--config` pointing at a secret-free Gudswap config.
6. Read JSON from `--out`. Do not vendor `seo_engine/` into Gudswap.

Live fetch of `https://www.gudswap.com/` is **not** authorized by this handoff. Fixture smoke is the A9-validated path.

## Input schema

The engine has no `region` config key. Supply region as operator context in facts, seeds, GEO prompts, and later B0 notes.

### Site

| Field | Where | Fixture example | Gudswap later |
|---|---|---|---|
| `site.origin` | run config | `https://own.example.test/` | `https://www.gudswap.com/` after B authorization |
| `site.label` | run config | `fixture-own-site` | operator label |
| own-site URL list | `urls.txt` or sitemap-derived operator list | `fixtures/own-site/urls.txt` | confirmed public Gudswap URLs |

Config schema: `docs/design/schemas/run-config.schema.json`. Example: `config/seo-engine.example.json`.

### Region

| Field | Where | Notes |
|---|---|---|
| Target geography | facts file, seed list, GEO prompts, B0 notes | Bengaluru / Bangalore is a brief hypothesis until B0 confirms operations |
| Language | operator notes | English/Kannada demand is unmeasured |
| Service area | facts file | Do not invent addresses, hours, or coverage |

### Business facts

File shape matches `fixtures/facts.json`:

```json
{
  "facts": [
    {
      "id": "fact-hours",
      "claim": "Weekday hours are 10:00 to 18:00",
      "text": "weekday hours"
    }
  ]
}
```

`text` is the substring used by GEO `facts_in_text`. `claim` is the human-readable statement. Gudswap facts remain unverified until B0. Instagram, pickup eligibility, hours, rewards, and impact claims must not be invented.

Point `--facts` or config `facts_file` at the confirmed file.

### Reference URLs

| Input | File | Role |
|---|---|---|
| Own-site URLs | `urls.txt` | Pages to audit and extract |
| Competitor / reference URLs | `competitor_urls_file` or `--urls` | Operator-named public pages only |
| Seed queries | `seeds.txt` | `operator_seed_hypothesis`, not verified keywords |
| Optional GSC export | `gsc-export.json` | First-party rows after approval; fixture file for demo |
| GEO prompts | `geo/prompts.json` | Representative customer prompts |
| GEO observations | `geo/observations.json` | Dated fixture or manual rows |

Brief seed hypotheses, still unverified: clothes donation Bangalore, old clothes pickup Bengaluru, textile recycling Bangalore, responsible disposal of damaged clothing, community/corporate clothes collection drives.

Named later references from the brief, not yet independently evaluated as organic competitors: EcoFlyp, Goonj, Saahas, EcoDhaga. The engine fetches only URLs the operator lists. It does not scrape Google SERPs.

### Minimal later config overlay

Copy `config/seo-engine.example.json`. Change only secret-free fields:

```json
{
  "site": {
    "origin": "https://www.gudswap.com/",
    "label": "gudswap"
  },
  "execution_mode": "fixture",
  "facts_file": "/absolute/path/supplied-by-gudswap-session/facts.json",
  "competitor_urls_file": "/absolute/path/supplied-by-gudswap-session/competitors.txt",
  "seed_queries_file": "/absolute/path/supplied-by-gudswap-session/seeds.txt"
}
```

Keep `respect_robots: true`, approvals `false`, and credential values out of the file. Absolute input paths are resolved as given; relative paths resolve from the engine repository root.

## Output schema

Every artifact uses the envelope in `docs/design/schemas/envelope.schema.json`: `schema_version`, `artifact_type`, `run_id`, `collected_at`, `execution_mode`, `engine_version`, `tools`, `coverage`, `unavailable`, `limitations`, `cost`.

| Artifact | Schema | Phase B use |
|---|---|---|
| `audit-report.json` | `docs/design/schemas/audit-report.schema.json` | G03 technical baseline |
| `extraction-record.json` | `docs/design/schemas/extraction-record.schema.json` | G02/G05 page evidence |
| `gap-report.json` | `docs/design/schemas/gap-report.schema.json` | G02/G05 gaps with separate source columns |
| `opportunity-report.json` | `docs/design/schemas/opportunity-report.schema.json` | G05 briefs; human review required |
| `access-register.json` | `docs/design/schemas/access-register.schema.json` | E08/G04 evidence limits |
| `geo-prompt-log.json` | `docs/design/schemas/geo-prompt-log.schema.json` | G08 observations vs estimates |
| `validation-record.json` | `docs/design/schemas/validation-record.schema.json` | Repeatability |
| `fetch-record.json` | `docs/design/schemas/fetch-record.schema.json` | Fetch provenance |

Data-class labels that must stay separate: `extracted_page_term`, `sitemap_topic`, `operator_seed_hypothesis`, `gsc_query_row`, `provider_rank_or_volume`, `lab_metric`, `geo_observation`, `geo_estimate`.

Missing volume, rank, difficulty, field CWV, and citation counts stay `null` or `unavailable`. They are never stored as zero.

## Commands

Work from the engine path unless `--config` and `--out` use absolute paths.

Fixture smoke:

```bash
cd /Users/mayankjain/seo-engine
.venv/bin/pip install -e .
.venv/bin/seo-engine run --mode fixture --fixture-dir fixtures --out artifacts/runs/gudswap-smoke
```

Fallback if the console script is absent:

```bash
cd /Users/mayankjain/seo-engine
PYTHONPATH=. .venv/bin/python -m seo_engine run --mode fixture --fixture-dir fixtures --out artifacts/runs/gudswap-smoke
```

Later live Gudswap run, only after Phase B authorization **and** `--approve-live-fetch`:

```bash
cd /Users/mayankjain/seo-engine
.venv/bin/seo-engine run \
  --mode live_public \
  --approve-live-fetch \
  --config /absolute/path/supplied-by-gudswap-session/seo-engine.gudswap.json \
  --out /absolute/path/supplied-by-gudswap-session/engine-runs/b-baseline
```

The live command is documented for the later session. A9 did not run it.

## Test smoke check

A9 ran this fixture smoke on 2026-12-19.

```bash
cd /Users/mayankjain/seo-engine
PYTHONPATH=. .venv/bin/python -m seo_engine --help
PYTHONPATH=. .venv/bin/python -m unittest discover -s tests -v
PYTHONPATH=. .venv/bin/python -m seo_engine run --mode fixture --fixture-dir fixtures --out artifacts/runs/a9-demo-run
PYTHONPATH=. .venv/bin/python -m seo_engine validate --fixture-dir fixtures --out artifacts/runs/a9-demo-validate
```

Actual results:

- `--help` exit 0
- `Ran 35 tests in 21.736s` / `OK`
- `run` exit 0; wrote `artifacts/runs/a9-demo-run/validation-record.json`
- `validate` exit 0
- Contract checks 1–8 `pass`; fixture rerun `pass`; live-smoke `untested`
- Fresh editable install console script also ran fixture `run` to `artifacts/runs/a9-fresh-run` with exit 0
- After `.venv/bin/pip install -e .`, the `docs/usage.md` console-script block wrote `artifacts/runs/demo-*` and exited 0

A later Gudswap session should rerun the fixture smoke and confirm exit 0 before using any live inputs.

## Report paths

Engine reports:

- `reports/engine-final.md`
- `reports/engine-validation.md`
- `reports/benchmark-results/`

A9 fixture outputs:

- `artifacts/runs/a9-demo-run/`
- `artifacts/runs/a9-demo-validate/`
- `artifacts/runs/a9-fresh-run/`

`artifacts/` is gitignored generated output. Re-run the smoke check to recreate it.

## Known limitations

- Fixture success does not prove live extraction quality.
- Live public-page checks, live Lighthouse, live KeyBERT, and Playwright remain untested.
- Duplicate canonical tags are not flagged; the first href is kept.
- Malformed HTML can yield a polluted title and empty main text.
- Term clusters are first-word buckets, not semantic clusters.
- Facts-in-text is a substring match, not a human claim review.
- Robots-skipped pages keep empty `main_text` and no `extract_pointer`.
- Seed-to-page mapping checks own-site terms and URLs.
- Content decay, field CWV, schema validation, URL Inspection, paid rank/backlinks, and automated GEO collection remain unavailable.
- Access register can list Google Search Console as `unavailable` even when fixture GSC-shaped rows are loaded. Those rows stay labeled `fixture: true`.
- Gudswap repository path, confirmed business facts, rankings, volumes, and citations are unknown in this handoff.
- No ranking, citation, traffic, or lead outcome is claimed.
- Phase B, Gudswap code changes, publication, and deployment were not executed.

## Approval reminder

This handoff does not approve live fetch, credentials, paid APIs, publication, account creation, deployment, or Gudswap edits. STOP ENGINE RUN after A9 review. Await separate B authorization.
