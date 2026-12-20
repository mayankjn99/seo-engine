# A6 — Interfaces and integration contract

- **Task:** A6-T01
- **Phase:** A6
- **Goal IDs:** E05, E06, E07, E08, E09, E10, E11
- **Design date:** 2026-12-19
- **Role:** seo-implementation-worker
- **Inputs:** `docs/design/architecture.md`; A5 output contracts; `docs/design/schemas/`
- **Status:** Design only. Commands below are the A7 contract. They are not implemented in A6.

Serialization is JSON for machine artifacts and Markdown is optional later in A9. Schemas live in `docs/design/schemas/`.

REST and MCP are omitted. The Cursor harness and later Phase B workspace can invoke a CLI and read JSON. Several shortlisted tools expose MCP; that does not require the engine to.

---

## CLI surface

Entry point planned for A7: `python -m seo_engine` and console script `seo-engine`.

Global flags:

| Flag | Meaning |
|---|---|
| `--config PATH` | Secret-free run config |
| `--mode fixture\|live_public\|live_credentialed` | Execution mode. Default `fixture` |
| `--out DIR` | Run output directory |
| `--fixture-dir DIR` | Fixture pack root |
| `--approve-live-fetch` | Required for `live_public` |
| `--approve-credentials` | Required for credentialed import beyond a local file the operator already exported |
| `--approve-paid` | Required before any paid adapter may run. MVP paid adapters still refuse until implemented |
| `--no-cache` | Bypass cache reads |

Exit codes:

| Code | Meaning |
|---|---|
| 0 | Success |
| 2 | Contract or config error |
| 3 | Policy refusal (robots, SSRF, approval missing, budget) |
| 4 | Provider unavailable; artifacts still written with `unavailable` |
| 5 | Tool or subprocess failure |

Partial runs write artifacts and exit 4 when required optional metrics are missing. They do not fill zeros.

---

## Commands

### `seo-engine fetch`

Fetch operator URLs or fixture HTML. Writes `fetch-record.json`.

```bash
seo-engine fetch --mode fixture --fixture-dir fixtures/own-site --out artifacts/runs/demo-fetch
```

### `seo-engine extract`

Public content extraction for own site and/or competitor URL list.

```bash
seo-engine extract \
  --mode fixture \
  --fixture-dir fixtures/competitors \
  --urls fixtures/competitors/urls.txt \
  --out artifacts/runs/demo-extract
```

Live form, only when a later packet allows a request budget:

```bash
seo-engine extract \
  --mode live_public \
  --approve-live-fetch \
  --config config/seo-engine.example.json \
  --urls competitors.txt \
  --out artifacts/runs/live-extract
```

### `seo-engine audit`

Own-site baseline audit. Runs HTML checks, optional Playwright render, extruct, and Lighthouse subprocess when Chrome and the Node binary are present. If Lighthouse cannot run, lab metrics stay unavailable.

```bash
seo-engine audit \
  --mode fixture \
  --fixture-dir fixtures/own-site \
  --out artifacts/runs/demo-audit
```

### `seo-engine gap`

```bash
seo-engine gap \
  --own artifacts/runs/demo-extract/extraction-own.json \
  --competitors artifacts/runs/demo-extract/extraction-competitors.json \
  --seeds fixtures/seeds.txt \
  --out artifacts/runs/demo-gap
```

Optional `--gsc fixtures/gsc-rows.json` adds `gsc_query_row` without merging columns.

### `seo-engine opportunities`

```bash
seo-engine opportunities \
  --audit artifacts/runs/demo-audit/audit-report.json \
  --gap artifacts/runs/demo-gap/gap-report.json \
  --facts fixtures/facts.json \
  --out artifacts/runs/demo-opportunities
```

### `seo-engine access`

```bash
seo-engine access \
  --mode fixture \
  --gsc-export fixtures/gsc-export.json \
  --out artifacts/runs/demo-access
```

Without `--gsc-export`, GSC stays `unavailable`. The command never opens a browser login.

### `seo-engine geo`

```bash
seo-engine geo \
  --mode fixture \
  --geo-mode fixture \
  --prompts fixtures/geo/prompts.json \
  --observations fixtures/geo/observations.json \
  --audit artifacts/runs/demo-audit/audit-report.json \
  --out artifacts/runs/demo-geo
```

`--geo-mode manual` reads operator observation files. `--geo-mode authorized_provider` exits 3 until a real approved adapter exists.

### `seo-engine validate`

Reruns fixture commands and asserts contract-critical fields.

```bash
seo-engine validate --fixture-dir fixtures --out artifacts/runs/demo-validate
```

### `seo-engine run`

Ordered pipeline: access → audit → extract → gap → opportunities → geo → validate. Same flags as the individual commands.

```bash
seo-engine run --mode fixture --fixture-dir fixtures --out artifacts/runs/demo-run
```

---

## Sample fixture output (illustrative contract, not a measured run)

These samples show required fields. They are design examples. A6 did not execute the tools.

### Extraction term

```json
{
  "text": "clothes donation",
  "data_class": "extracted_page_term",
  "score": 0.42,
  "model_name": "fixture-stub",
  "model_revision": null,
  "source": "keybert"
}
```

The score is an extraction score. It is not difficulty or rank. The phrase `clothes donation` in a Gudswap seed file would be `operator_seed_hypothesis`, not this class.

### Audit unavailable list (required when sources were not used)

```json
{
  "unavailable": [
    {"field": "field_cwv", "reason": "paid_provider_absent", "detail": "Lab Lighthouse only"},
    {"field": "schema_validation", "reason": "deferred", "detail": "Extraction is not validation"},
    {"field": "url_inspection", "reason": "credential_absent", "detail": null},
    {"field": "index_census", "reason": "not_applicable", "detail": "site: is not a census"}
  ]
}
```

### Gap columns

```json
{
  "columns": {
    "extracted_page_term": {"present": true, "item_count": 12, "unavailable_reason": null},
    "sitemap_topic": {"present": true, "item_count": 4, "unavailable_reason": null},
    "operator_seed_hypothesis": {"present": true, "item_count": 5, "unavailable_reason": null},
    "gsc_query_row": {"present": false, "item_count": null, "unavailable_reason": "credential_absent"},
    "provider_rank_or_volume": {"present": false, "item_count": null, "unavailable_reason": "paid_provider_absent"}
  }
}
```

### Access register source

```json
{
  "source_name": "paid_rank",
  "class": "paid",
  "authorization_state": "unavailable",
  "last_successful_collection": null,
  "mvp_without_it": "No rank rows. Gap report leaves provider_rank_or_volume absent."
}
```

### GEO observation vs estimate

```json
{
  "observation_id": "obs-001",
  "prompt_id": "p1",
  "provider": "fixture-provider",
  "observed_at": "2026-12-19T00:00:00Z",
  "data_class": "geo_observation",
  "mention": true,
  "citation": false,
  "cited_urls": [],
  "factual_notes": "Fixture row. Not a live provider check.",
  "fact_check": "no_fact_file",
  "fixture": true
}
```

A vendor citability score, if an operator records one, uses `data_class: geo_estimate` in the `estimates` array.

---

## Provider contracts

Every adapter returns `provider-result.schema.json`.

| Method | Input | Output | Default implementation |
|---|---|---|---|
| `FetchProvider.fetch(url)` | URL, budget, robots policy | Fetch row | Trafilatura/HTTP; fixture reader |
| `RenderProvider.render(url)` | URL | Rendered HTML | Playwright Python; fixture HTML |
| `ExtractProvider.extract(html, url)` | HTML | Page extract | Trafilatura |
| `TermProvider.extract(text)` | Cleaned text | `extracted_page_term` rows | KeyBERT or fixture stub |
| `AuditProvider.audit(fetches)` | Fetch/HTML set | Issues and page rows | Python HTML auditor |
| `StructuredDataProvider.extract(html)` | HTML | `extracted_structured_data` | extruct |
| `LighthouseProvider.run(url)` | URL or fixture JSON | `lab_metric` | Node subprocess or fixture JSON |
| `GscProvider.load(path)` | Export file | `gsc_query_row` | File import; no login |
| `PaidRankProvider.collect()` | none in MVP | refused/unavailable | Stub that returns no rows |
| `GeoProvider.load(mode)` | fixture or manual files | observations | File loaders only |

Replacement rule: analysis modules depend on these methods, not on Trafilatura or Lighthouse types. A later Crawl4AI fetch adapter can replace Trafilatura fetch if it honors robots, budgets, and the fetch-record schema.

Paid stubs must not synthesize ranks. Returning empty rows with `unavailable` is required. Returning sample ranks labeled as live is forbidden.

---

## Config contract

Secret-free example planned for A7: `config/seo-engine.example.json`, validated by `run-config.schema.json`.

Rules:

- `respect_robots` is constantly true
- `allow_private_networks` is constantly false
- `keyllm_enabled` is constantly false
- Credential fields are environment variable **names**
- Fixture mode is the default
- Live modes need approval flags

No real `.env` is committed.

---

## Schema index

| File | Artifact |
|---|---|
| `docs/design/schemas/envelope.schema.json` | Shared provenance |
| `docs/design/schemas/run-config.schema.json` | Operator config |
| `docs/design/schemas/provider-result.schema.json` | Adapter return |
| `docs/design/schemas/fetch-record.schema.json` | Fetch |
| `docs/design/schemas/extraction-record.schema.json` | E05 extraction |
| `docs/design/schemas/audit-report.schema.json` | E06 audit |
| `docs/design/schemas/gap-report.schema.json` | E05 gap |
| `docs/design/schemas/opportunity-report.schema.json` | E07 report |
| `docs/design/schemas/access-register.schema.json` | E08 access |
| `docs/design/schemas/geo-prompt-log.schema.json` | E09 GEO |
| `docs/design/schemas/validation-record.schema.json` | E10/E11 validation |

Envelope `$ref` targets are relative file names. A7 validators should load the schema directory as a base and use JSON Schema Draft 2020-12.

`envelope.schema.json` is a composition mixin. It requires the shared provenance fields and does not set `unevaluatedProperties`. Each artifact schema `allOf`-refs the envelope, adds artifact fields, and then sets `unevaluatedProperties: false` on the composed object. Validating a full artifact against the envelope alone is not the artifact contract.

Extraction pages must include `main_text` as a string or `extract_pointer` as a non-empty string. Audit reports must list `field_cwv`, `schema_validation`, `url_inspection`, and `index_census` in `unavailable` when those sources were not used. The MVP default path does not use those sources.

---

## Integration contract

### Cursor harness

The orchestrator or a later skill runs `seo-engine` commands, then reads JSON from `--out`. No engine daemon. No MCP registration in the MVP.

### Callable modules

A7 modules expose the same operations as the CLI so tests can call Python functions without subprocesses, except Lighthouse, which remains a subprocess even in integration tests unless a fixture JSON is supplied.

### Phase B / Gudswap workspace

Phase B consumes:

- `audit-report.json` for G03
- `extraction-record.json` and `gap-report.json` for G02/G05
- `opportunity-report.json` for G05
- `access-register.json` for E08/G04 evidence limits
- `geo-prompt-log.json` for G08

Phase B supplies Gudswap URLs, competitor URLs, confirmed facts, and later authorized exports. The engine does not read the Gudswap application repository.

### Repeatability

A8 compares contract-critical fields across fixture reruns:

- data-class labels
- unavailable field names
- issue IDs
- gap column presence
- opportunity evidence IDs
- access-register authorization states

Timestamps, run IDs, and extraction scores may vary if a live model ran. Fixture stub mode keeps scores stable.

---

## Error and refusal behavior

| Condition | Behavior |
|---|---|
| robots.txt disallows | Skip URL; increment `urls_skipped_robots`; do not fetch |
| Private IP / SSRF | Refuse; exit 3 |
| Live mode without approval | Refuse; exit 3 |
| Paid flag without implemented adapter | Refuse; exit 3; write access register |
| Lighthouse missing | Audit continues; lab metrics unavailable; exit 4 |
| Model missing in live term mode | Terms from headings still emit; KeyBERT terms unavailable |
| GSC file absent | `gsc_query_row.present = false` |
| GEO authorized_provider without adapter | Refuse; do not invent observations |

---

## What is not an interface

- No REST port
- No MCP tools
- No dashboard routes
- No SEOnaut UI on port 9000
- No LHCI server upload URL
- No webhook or CMS publish API

A9 may document invocation. It should not add a network API unless a later review finds the CLI insufficient.
