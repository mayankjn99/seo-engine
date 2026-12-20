# A6 — Implementation plan

- **Task:** A6-T01
- **Phase:** A6 design for later A7 work
- **Goal IDs:** E04, E05, E06, E07, E08, E09, E10, E11, E12
- **Design date:** 2026-12-19
- **Role:** seo-implementation-worker
- **Inputs:** `docs/design/architecture.md`; `docs/design/interfaces.md`; `docs/design/schemas/`; `docs/design/acceptance-measurement-plan.md`; `docs/design/scope-decision.md`
- **Status:** Plan only. No task below was implemented in A6. No dependency was installed.

A7 implements these tasks in order unless a packet splits them. Each task names the original requirement, writable paths, dependencies, and the acceptance test that later A8 can rerun.

Do not add deferred collectors. Do not describe a stub as a working provider.

---

## Implementation order

```
A7-T01 skeleton
   -> A7-T02 policy/fetch/cache
        -> A7-T03 extract
             -> A7-T04 terms
                  -> A7-T06 gap
        -> A7-T05 audit HTML + structured data
             -> A7-T07 Lighthouse adapter
                  -> A7-T08 opportunities
   -> A7-T09 access register
   -> A7-T10 GEO modes
A7-T01..T10 -> A7-T11 validate + pipeline
```

A7-T09 and A7-T10 can start after A7-T01. A7-T08 needs audit and gap. A7-T11 needs all prior tasks.

---

## Shared A7 rules

- Pin dependencies only after license notice and install-script review.
- Keep exploratory clones in `.research-clones/`, never in `seo_engine/`.
- Fixture tests are required. Live fetches need a later packet and `--approve-live-fetch`.
- Missing metrics stay `null` and listed in `unavailable`.
- Record actual commands and outputs. Do not claim a check ran unless it did.
- Python is the engine runtime. Lighthouse is a Node subprocess.
- No REST, MCP, database, dashboard, or agent framework.

Proposed A7 layout (created in A7, not in A6):

- `pyproject.toml` or `requirements.txt` with pins
- `seo_engine/` package
- `fixtures/`
- `tests/`
- `config/seo-engine.example.json`
- `package.json` only if needed to pin Lighthouse locally

---

## A7-T01 — Package skeleton, config, envelope, CLI stub

| Field | Value |
|---|---|
| Requirements | E10, E12 |
| Depends on | A6 PASS |
| Writable | `seo_engine/`, `pyproject.toml` or equivalent, `config/seo-engine.example.json`, `tests/test_cli_help.py`, `tests/test_config.py` |
| Non-goals | Fetch, audit logic, live network |

**Work.** Create the Python package, argparse CLI with the commands in `interfaces.md`, config loader, envelope helper, and schema validation hook. Commands other than `--help` may exit with “not implemented” until their task lands. Example config contains no secrets.

**Acceptance test.** `python -m seo_engine --help` lists `fetch`, `extract`, `audit`, `gap`, `opportunities`, `access`, `geo`, `validate`, and `run`. Loading `config/seo-engine.example.json` succeeds. A config with `respect_robots: false` is rejected. Classification: `tested` after the command runs.

---

## A7-T02 — Policy, fetch, cache, fixtures

| Field | Value |
|---|---|
| Requirements | E05, E06, E10 |
| Depends on | A7-T01 |
| Writable | `seo_engine/policy.py`, `seo_engine/fetch.py`, `seo_engine/cache.py`, `seo_engine/providers/fixture.py`, `fixtures/own-site/`, `tests/test_fetch_fixture.py`, `tests/test_policy.py` |
| Non-goals | Google SERP fetch, stealth, credentialed browsing |

**Work.** Implement robots allow/deny, SSRF public-host check, URL budget, timeout, delay, retry, file cache, and fixture fetch. Live fetch stays behind approval. Output `fetch-record.json`.

**Acceptance test.** Fixture fetch writes URL, retrieval time, robots status, and cache flag. A fixture robots disallow skips the URL. A URL with host `127.0.0.1` is refused. Live fetch without approval exits 3. Classification: `mocked` for fixtures; live fetch `untested` unless a later packet authorizes it.

---

## A7-T03 — Public content extraction

| Field | Value |
|---|---|
| Requirements | E05 |
| Depends on | A7-T02 |
| Writable | `seo_engine/extract.py`, `seo_engine/render.py`, `seo_engine/sitemap.py`, `fixtures/competitors/`, `tests/test_extract_fixture.py` |
| Non-goals | SERP competitor discovery; labeling terms as rankings |

**Work.** Trafilatura extract of title, main text, metadata, links, headings. Playwright render only when needed, isolated context, no stored cookies. Optional sitemap topics labeled `sitemap_topic`. Competitor set source is operator list or fixture.

**Acceptance test.** Fixture competitor HTML produces `extraction-record.json` with source URL, retrieval date, headings, extract, and links. Measurement-plan fixture row: terms labeled `extracted_page_term`. Fail if any term is labeled ranking or volume. Classification: `mocked`.

---

## A7-T04 — Term extraction

| Field | Value |
|---|---|
| Requirements | E05, E10 |
| Depends on | A7-T03 |
| Writable | `seo_engine/terms.py`, `tests/test_terms_fixture.py` |
| Non-goals | KeyLLM; presenting scores as difficulty |

**Work.** KeyBERT on cleaned text with sentence-transformers. Fixture mode stubs embeddings and does not download a model. Live mode records model name; A7 pins the MiniLM revision after the first successful local load. KeyLLM stays disabled.

**Acceptance test.** Fixture extract includes KeyBERT-or-stub terms with `data_class: extracted_page_term`, `model_name`, and score documented as extraction score. Fail if score fields are named difficulty or rank. Classification: `mocked` for stub; live model load `untested` until run.

---

## A7-T05 — HTML audit and structured-data extraction

| Field | Value |
|---|---|
| Requirements | E06 |
| Depends on | A7-T02 |
| Writable | `seo_engine/audit_html.py`, `seo_engine/structured.py`, `tests/test_audit_fixture.py` |
| Non-goals | Running SEOnaut+MySQL; schema.org pass/fail; field CWV |

**Work.** Review SEOnaut issue concepts in isolation if needed, then implement Python checks for status, redirects, canonicals, robots, sitemaps, metadata, headings, links, duplication. Run extruct on fetched HTML. Always list `field_cwv`, `schema_validation`, `url_inspection`, and `index_census` unavailable unless those sources ran. Lab metrics may still be empty until A7-T07.

**Acceptance test.** Measurement-plan own-site fixture: issue IDs, URLs, timestamps present; `field_cwv`, `schema_validation`, and `url_inspection` marked unavailable. Fail if missing metrics are 0, if lab CWV is labeled field, or if extraction is labeled schema validation. Classification: `mocked`.

---

## A7-T06 — Gap detection with provenance

| Field | Value |
|---|---|
| Requirements | E05 |
| Depends on | A7-T03, A7-T04 |
| Writable | `seo_engine/gap.py`, `fixtures/seeds.txt`, `tests/test_gap_fixture.py` |
| Non-goals | Merging source columns; inventing volume |

**Work.** Build the five source columns. Emit gap rows with source citations. Optional term clusters labeled `term_cluster`. Page map uses fetched URLs only. Intent labels, if present, are hypotheses.

**Acceptance test.** Measurement-plan gap fixture: separate source columns; seed queries labeled `operator_seed_hypothesis`. Fail if columns merge or missing volume is 0. Contract assertion: no `extracted_page_term` presented as `gsc_query_row` or `provider_rank_or_volume`. Classification: `mocked`.

---

## A7-T07 — Lighthouse Node subprocess adapter

| Field | Value |
|---|---|
| Requirements | E06, E10 |
| Depends on | A7-T05 |
| Writable | `seo_engine/lighthouse.py`, `fixtures/own-site/lighthouse-mobile.json`, `tests/test_lighthouse_fixture.py`, optional local Node pin file |
| Non-goals | LHCI server; public upload; treating SEO score as rank; field CWV |

**Work.** If fixture Lighthouse JSON is present, normalize it. If live lab run is later authorized, invoke pinned `lighthouse` with argument list, timeout, JSON output, local Chrome. Store URL, timestamp, version, form factor. If the binary is absent, leave lab metrics unavailable.

**Acceptance test.** Fixture Lighthouse JSON yields `lab_metric` rows with LCP/INP/CLS when present in the fixture. Envelope still lists `field_cwv` unavailable. Fail if lab numbers are labeled field CWV. Live Lighthouse `untested` until a packet allows HTTP to a target. Classification: `mocked` for fixture JSON.

---

## A7-T08 — Content opportunity report

| Field | Value |
|---|---|
| Requirements | E07 |
| Depends on | A7-T05, A7-T06 |
| Writable | `seo_engine/opportunities.py`, `fixtures/facts.json`, `tests/test_opportunities_fixture.py` |
| Non-goals | Article generation; decay queue; automated link insertion; citation guarantees |

**Work.** Build opportunities from audit issues and gap rows. Quality checklist. Human-reviewed internal-link suggestions. Fact-file claim check when the file exists. Unsupported items `unavailable`.

**Acceptance test.** Measurement-plan opportunity fixture: each opportunity cites evidence IDs or is unavailable; quality checklist present. Fail on ranking or citation guarantee or magic word-count target. Classification: `mocked`.

---

## A7-T09 — Access register and GSC file import

| Field | Value |
|---|---|
| Requirements | E08, E10 |
| Depends on | A7-T01 |
| Writable | `seo_engine/access.py`, `seo_engine/providers/gsc_export.py`, `seo_engine/providers/paid_stub.py`, `fixtures/gsc-export.json`, `tests/test_access_fixture.py` |
| Non-goals | GSC login; SERP scrape; paid API calls; invented backlinks |

**Work.** Write the access register for every listed source. Import GSC-shaped fixture or operator export into `gsc_query_row` without mixing classes. Paid stubs return refused/unavailable and zero rows.

**Acceptance test.** Measurement-plan ranking/backlink support fixture: unavailable sources listed; fixture GSC rows labeled fixture. Contract assertion: access register lists GSC, analytics, GBP, paid rank, paid backlinks, and GEO collector as authorized, unauthorized, or unavailable. Fail if missing ranks are stored as 0. Classification: `mocked`. Paid provider live call `n/a` unless later approved.

---

## A7-T10 — GEO fixture, manual, and authorized-provider gate

| Field | Value |
|---|---|
| Requirements | E09 |
| Depends on | A7-T01, A7-T05 |
| Writable | `seo_engine/geo.py`, `fixtures/geo/`, `tests/test_geo_fixture.py` |
| Non-goals | Multi-provider collector; citability scores as observations; llms.txt requirement |

**Work.** Implement `fixture` and `manual` modes against `geo-prompt-log.schema.json`. Own-site checks reuse audit crawlability, facts-in-text, and structured-data extraction. `authorized_provider` refuses until a real adapter and approval exist. Estimates stay in `estimates`.

**Acceptance test.** Measurement-plan GEO fixture: unavailable collector listed; rows labeled observation or estimate. Contract assertion: GEO logs name provider and date and separate mentions, citations, and estimates. Fail on invented citation counts or a one-day “GEO result” claim. `--geo-mode authorized_provider` exits 3. Classification: `mocked`.

---

## A7-T11 — Validate command, pipeline, and fixture rerun

| Field | Value |
|---|---|
| Requirements | E10, E11, E12 |
| Depends on | A7-T01 through A7-T10 |
| Writable | `seo_engine/validate.py`, `seo_engine/cli.py` pipeline wiring, `tests/test_validate_rerun.py`, `docs/design/` only if a later packet allows; otherwise A7 result artifacts named by that packet |
| Non-goals | A8 benchmark claims; live SEO outcomes |

**Work.** `seo-engine validate` reruns fixture commands, writes `validation-record.json`, and asserts measurement-plan contract items 1–10 that fixtures can cover. `seo-engine run` executes the ordered pipeline in fixture mode.

**Acceptance test.** Same fixtures rerun twice. Contract-critical fields match. Commands and results stored. Missing-metric assertions present. Fail if the second run drops unavailable labels or changes data classes. Classification: `mocked`. Live smoke remains `untested` until authorized.

---

## Requirement coverage

| ID | Tasks | Acceptance source |
|---|---|---|
| E04 | Design already frozen in A5; A6 architecture | A6 review, not an A7 code task |
| E05 | A7-T02, A7-T03, A7-T04, A7-T06 | Extraction and gap fixture tests |
| E06 | A7-T02, A7-T05, A7-T07 | Audit and Lighthouse fixture tests |
| E07 | A7-T08 | Opportunity fixture test |
| E08 | A7-T09 | Access register fixture test |
| E09 | A7-T10 | GEO fixture and refusal tests |
| E10 | A7-T01, A7-T02, A7-T04, A7-T07, A7-T09, A7-T11 | CLI, fixtures, provider replacement |
| E11 | A7-T11 | Validation record; A8 reruns |
| E12 | A7-T01, A7-T11 | Packets and artifacts; no generic runtime |

E01–E03 remain research reuse. G01–G10 and N01 stay Phase B.

---

## Pins A7 must confirm before install

Taken from A2 snapshots. Runtime still untested.

| Item | Pin target |
|---|---|
| trafilatura | >=2.4.0 |
| playwright | match A2 v1.66.1 family after review |
| extruct | 0.18.0 after review |
| keybert | 0.9.0 |
| sentence-transformers | 6.3.0; MiniLM revision after first load |
| lighthouse | 13.9.1 |
| @lhci/cli | 0.18.0 if used |
| Node | 22 LTS |
| Python | >=3.11 |

Disable Trafilatura insecure SSL fallback. Playwright browsers installed locally. No Crawl4AI or SEOnaut install on the default path.

---

## Out of scope for A7 MVP

- Paid provider implementations that return data
- GSC OAuth login
- CrUX/PSI
- Hosted schema validators
- SERP discovery, SerpBear, map pack
- Automated GEO collection
- MCP/REST
- Gudswap code changes
- Production deployment

---

## A6 checks (this packet)

Documentary only:

- Architecture, interfaces, schemas, and this plan exist
- E04–E12 appear in the design artifacts
- Each A7 task names a requirement and an acceptance test
- No `tools/` implementation claimed as working; A6 creates no engine package
- REST/MCP/database/dashboard not selected
- Governance files unchanged

These checks do not substitute for A7/A8 tool tests.
