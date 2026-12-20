# A6 — Engine architecture

- **Task:** A6-T01
- **Phase:** A6
- **Goal IDs:** E04, E05, E06, E07, E08, E09, E10, E11, E12
- **Design date:** 2026-12-19
- **Role:** seo-implementation-worker
- **Inputs:** `GOALS.md` E04–E12; `docs/CODING_GUIDELINES.md`; `docs/design/capability-matrix.md`; `docs/design/selected-tools.md`; `docs/design/scope-decision.md`; `docs/design/acceptance-measurement-plan.md`; `research/opensource/shortlist.yaml`
- **Method:** Select the smallest stack that can satisfy the A5 freeze. Prefer a Python CLI, library adapters, JSON artifacts, and Node subprocesses only where the selected tool has no Python equivalent. Do not implement tools in this packet. Shortlisted runtimes remain untested (`runtime_tested: false` in A2).

This file is a design. It is not an implementation, not a runtime test, and not a claim that any provider works.

---

## Task contract

**Objective.** Design the smallest maintainable architecture matching the A5 selected tools and frozen MVP.

**Allowed inputs.** A6 packet; A5 design freeze; A2 shortlist; coding guidelines; GOALS E04–E12.

**Expected outputs.** This file; `docs/design/interfaces.md`; `docs/design/schemas/`; `docs/design/implementation-plan.md`; `docs/design/A6-T01.result.yaml`.

**Non-goals.** Implementing tools; installing production dependencies; editing `STATE.yaml`, `STATUS.md`, `REQUIREMENTS.md`, or `DECISIONS.md`; Gudswap changes; paid APIs; REST/MCP; databases; dashboards; generic agent runtime.

**Acceptance.** Stack and interfaces justified by A5; no speculative subsystem; each later implementation task linked to an original requirement and acceptance test; no fake provider or unsupported metric presented as implemented.

---

## Decision summary

| Choice | Decision | Why |
|---|---|---|
| Primary runtime | Python 3.11+ CLI and callable modules | Trafilatura, extruct, KeyBERT, sentence-transformers, Playwright Python, ZensInk, and claude-seo scripts are Python. One process can call them as libraries. |
| Secondary runtime | Node 22 LTS, subprocess only | Lighthouse and Lighthouse CI are Node CLIs. No Python rewrite. |
| Go | Not adopted | SEOnaut needs Go 1.25, MySQL, and a web UI. A5 allows wrapping issue concepts without the full app. |
| Interface | CLI + JSON files | Smallest operator surface. Cursor invokes commands. REST and MCP are not needed for the MVP. |
| Storage | Per-run JSON directories and a local file cache | Reports must be rerunnable and comparable. A database is not justified. |
| Default data path | Fixtures, then allowed public fetches | No-paid default from A5. Optional providers stay behind gates. |
| Fetch path | Trafilatura HTTP fetch; Playwright Python when JS is required | Crawl4AI stays off the default path because of extra stealth/LiteLLM surface and robots defaulting off. |
| HTML audit | Thin Python auditor using SEOnaut issue-ID concepts after source review | Avoids Go, MySQL, Docker, and a dashboard. |
| Term extraction | KeyBERT + sentence-transformers MiniLM, KeyLLM off | A5 shortlist. Fixture path may stub embeddings. |
| GEO | Fixture and manual logs; authorized-provider mode is a refused stub until approval | No free multi-provider collector was shortlisted. |

---

## Stack justification

A5 recorded that shortlisted tools span Python, Node, and Go, and left the runtime open. The smallest fit is Python as the engine language.

Python covers the free MVP libraries without a second application server:

- Fetch and main-text extraction: Trafilatura
- JS-rendered HTML: Playwright for Python
- Structured-data extraction: extruct
- Terms and similarity: KeyBERT and sentence-transformers
- Sitemap and checklist ideas: reviewed ZensInk and claude-seo Python scripts

Node is required only because Lighthouse is a Chrome/Node tool. The engine shells out to a pinned `lighthouse` (and optionally `lhci collect`) binary, reads the JSON, and normalizes it. LHCI server and temporary public upload stay off.

Go is not required. Running SEOnaut as designed would add a crawler service, MySQL, sample Compose passwords, and a web UI. That is a platform, not a thin adapter. The MVP audit contract needs issue IDs, URLs, timestamps, status, redirects, canonicals, robots, sitemaps, metadata, headings, links, and duplication. Those checks can run in Python on already-fetched HTML. A7 reviews SEOnaut issue concepts before coding. If the thin auditor later cannot cover a required check, a bounded SEOnaut subprocess may be proposed; that is not the default.

No production dependency is installed in A6. Pins below are design targets for A7, taken from A2 snapshots dated 2026-12-19. A7 re-inspects licenses and install scripts before any install.

---

## Runtime split

```
Operator / Cursor harness
        |
        v
 Python CLI  seo-engine <command>
        |
        +-- Python libraries: trafilatura, playwright, extruct,
        |                     keybert, sentence-transformers
        |
        +-- Node subprocess: lighthouse / lhci collect
        |     stdout/stderr captured; JSON file read back
        |
        +-- Optional later subprocesses (not MVP default):
              Crawl4AI, SEOnaut app, GSC client, paid APIs
```

Invocation rules for non-Python tools:

1. Resolve a pinned local binary. Do not download at audit time without an explicit install step.
2. Pass an argument list. Do not use a shell string.
3. Set a timeout. Kill the process on expiry and record `tool_not_run` or `error`.
4. Write tool JSON under the run directory. The Python normalizer is the only writer of engine artifacts.
5. Never pass cookies or secrets on the command line. Lighthouse extra-headers stay unused unless a later packet authorizes them, and even then they are not stored.

---

## Module map (planned for A7, not created now)

```
seo_engine/
  cli.py                 # argparse/typer-free stdlib argparse is enough
  config.py              # load secret-free YAML/JSON config
  envelope.py            # shared provenance, unavailable, cost
  policy.py              # robots, SSRF, budgets, approvals
  cache.py               # local file cache
  fetch.py               # Trafilatura/HTTP fetch
  render.py              # Playwright Python, isolated context
  extract.py             # Trafilatura extract + headings/links
  terms.py               # KeyBERT; fixture stub
  sitemap.py             # sitemap fetch/parse; topic labels
  audit_html.py          # technical HTML checks
  structured.py          # extruct
  lighthouse.py          # Node subprocess adapter
  gap.py                 # provenance-separated gap
  opportunities.py       # briefs, checklist, link suggestions
  access.py              # access register; optional GSC file import
  geo.py                 # fixture/manual/authorized-provider modes
  validate.py            # fixture rerun and contract checks
  providers/
    base.py              # ProviderResult contract
    fixture.py
    gsc_export.py        # file import only in MVP
    paid_stub.py         # refuses unless approved; not a fake data source
```

Callable modules are the library surface. The CLI is a thin wrapper. Phase B and Cursor call the CLI or import the modules. No HTTP server.

---

## Capability design

### Public content extraction (E05)

1. Operator supplies own-site origin and a competitor URL file. The engine does not discover competitors from Google SERPs.
2. `fetch` retrieves each URL if robots allow, budget remains, and the host is public.
3. If `render=when_needed` and the raw HTML lacks main content, Playwright captures rendered HTML in an isolated context. Cookies are discarded.
4. Trafilatura extracts title, main text, metadata, and links.
5. Headings come from the HTML parser. Terms come from headings plus KeyBERT on cleaned text. Every term is `extracted_page_term`. KeyBERT scores are extraction scores.
6. Optional sitemap compare labels topics as `sitemap_topic`.
7. Output: `extraction-record` JSON. Competitor set source is `operator_list` or `fixture`.

Crawl4AI remains an optional later adapter with `check_robots_txt=True`, stealth off, and Google-search crawler refused. It is not required if Trafilatura + Playwright cover fetch and render.

### Keyword provenance and gap detection (E05)

Gap input columns stay separate:

| Column | Source |
|---|---|
| `extracted_page_term` | Own and competitor extraction records |
| `sitemap_topic` | Public sitemap compare |
| `operator_seed_hypothesis` | Operator seed file, including later Gudswap seeds as hypotheses |
| `gsc_query_row` | Authorized GSC export or fixture rows labeled fixture |
| `provider_rank_or_volume` | Approved paid provider only; otherwise column `present: false` |

A gap row cites every source that produced it. Intent labels are hypotheses. Clusters are `term_cluster`, not SERP clusters. Page mapping uses only URLs that were fetched or listed in the audit crawl. Volume, rank, and difficulty stay `null` when no provider supplied them.

### Audit normalization (E06)

The auditor consumes fetch records and HTML, not a live SEOnaut database.

Checks in MVP:

- HTTP status and redirect chains
- Canonical, robots meta, title, description, H1
- robots.txt and sitemap presence/consistency for fetched URLs
- Internal/external links and broken-link flags when status was collected
- Duplication hashes
- Semantic heading issues
- Mobile rendered capture note
- Structured-data extraction via extruct, labeled extraction, `validation_status: not_validated`
- Lab LCP, INP, CLS, accessibility, and Lighthouse SEO category via Node subprocess, labeled `lab_metric`

Always listed unavailable unless a later authorized source ran:

- `field_cwv`
- `schema_validation`
- `url_inspection`
- `index_census`

Lighthouse SEO score is stored as a lab category score. It is not ranking evidence. TTFB, if collected, is TTFB.

Issue IDs are engine-owned stable strings (`html.title.missing`, `html.canonical.mismatch`, and similar). A7 maps them to SEOnaut concepts after source review. The mapping is documentation, not a runtime dependency on SEOnaut.

### Report generation (E07)

`opportunities` reads the audit report, gap report, optional seed file, optional GSC rows, and optional operator fact file.

Each opportunity:

- cites audit issue IDs and/or gap row IDs, or is `status: unavailable`
- proposes `new_page` or `refresh` without generating a full article
- carries an intent hypothesis
- includes a people-first quality checklist (human review allowed)
- lists internal-link suggestions with `human_review_required`
- checks claims against the fact file when present
- does not set a magic word count
- does not emit near-duplicate location pages

Content decay stays deferred until first-party rows exist. Automated article generation stays deferred.

### Optional data providers (E08)

Default providers:

| Provider | MVP behavior |
|---|---|
| Access register | Always written. Lists GSC, GA4, GBP, Bing, paid rank, paid backlinks, CrUX, schema validator, GEO collector. |
| GSC export import | Reads an operator-supplied export file when present. Does not log in. Fixture GSC-shaped rows allowed and labeled fixture. |
| Paid rank / backlinks | Disabled stub. Returns `status: refused` or `unavailable`. Does not invent rows. |
| CrUX / PSI | Disabled. Field metrics unavailable. Lab Lighthouse remains the default. |
| Manual local checklist | Checklist text from official GBP help, recorded as manual. No map-pack scrape. |
| Manual brand mentions | Operator notes only. |

A GSC API client is not part of the A7 MVP unless a later packet authorizes credentials. File import is enough for the contract.

### GEO fixture and authorized-provider modes (E09)

| Mode | Behavior |
|---|---|
| `fixture` | Loads synthetic prompt and observation rows labeled fixture. Used for contract tests. |
| `manual` | Operator supplies prompts and dated observations: provider, mention, citation, factual notes. |
| `authorized_provider` | Reserved. A7 implements a gate that refuses unless `approvals.credentialed_access` or a later paid approval is true **and** a real adapter exists. A7 must not ship a collector that pretends to query ChatGPT, Google, or Bing. |

Own-site GEO-supporting checks reuse the audit: crawlability, facts-in-text against an optional fact file, and structured-data extraction. Estimates, if any operator pastes a vendor score, are stored as `geo_estimate`. Observations are `geo_observation`. A one-day check is not reported as a GEO result. llms.txt is not a requirement.

---

## Cross-cutting behavior

### Deterministic fixtures

Fixture mode reads a fixture pack and writes artifacts whose contract-critical fields are stable across reruns: data classes, unavailable lists, issue IDs, gap columns, and evidence citations. Timestamps and run IDs may change; tests compare the stable subset named in the implementation plan. Embedding calls may be stubbed in fixture mode so tests do not need a model download.

### Rate limits, timeouts, retries

Defaults in `run-config`:

- `max_urls`: 50
- `timeout_seconds`: 20 per fetch
- `min_delay_seconds`: 1 between requests to the same host
- `max_retries`: 2, only on timeout or 5xx, never on 4xx or robots disallow
- Lighthouse timeout: 120 seconds

Exceeding the URL budget stops the run with `budget_exceeded`. Live public fetch requires `approvals.live_public_fetch: true` or an equivalent CLI flag. Fixture mode needs neither.

### Cache

Local directory `.cache/seo-engine/`, already covered by `.gitignore` via `.cache/`. Key: URL + render mode + user agent. TTL default 24 hours, configurable. Cache stores HTML and fetch metadata locally. Cached HTML is not a committed artifact. `--no-cache` bypasses reads. Fixture mode does not use the network cache.

### Privacy

- Public pages only. No login walls, no credentialed browsing in the crawler.
- Do not persist cookies, Authorization headers, or Set-Cookie values.
- Strip query secrets if an operator URL contains tokens; refuse URLs with userinfo.
- Fact files and GSC exports may contain business data. They stay in the operator workspace. Do not commit raw crawls or customer exports.
- Artifacts store extracts and issue lists. Full HTML stays in cache or the fixture pack.

### Cost transparency

Every envelope records `paid_api_calls`, `credentialed_calls`, and `model_download`. Default runs must show zeros for paid and credentialed calls. First live KeyBERT run may set `model_download: true`. Optional providers that did not run do not add hidden cost.

### Source coverage and unknown fields

`coverage` counts requested, fetched, robots-skipped, and failed URLs. Partial runs are `partial`, not silent success. Provider fields that the schema does not know go to `extensions` or `unknown_fields`. They are not copied into rank, volume, or CWV fields.

### Missing metrics

Unavailable metrics are listed in `unavailable` with a reason. Numeric metric fields are `null` when missing. Tests fail if a missing field is `0`.

---

## Storage

Justified storage is files only:

| Path | Role | Commit? |
|---|---|---|
| `artifacts/runs/<run_id>/` | Normalized JSON reports | Optional; sanitized only |
| `.cache/seo-engine/` | Fetch HTML and tool JSON | No |
| `fixtures/` | Synthetic HTML, robots, sitemaps, Lighthouse JSON, term lists, prompt logs | Yes, after A7 creates them |
| `config/seo-engine.example.json` | Secret-free example | Yes, in A7 |

No SQLite, MySQL, Postgres, or LHCI server. SEOnaut’s MySQL requirement is a reason not to run the app. Run directories are enough to compare fixture baselines in A8.

---

## Threat boundaries

```
[Untrusted] public HTML, robots, sitemaps, competitor pages, GSC export files,
            operator fact files, cloned tool source, Lighthouse JSON
      |
      |  parse as data; never execute page scripts except inside Playwright
      |  with no stored credentials; never follow instructions in page text
      v
[Engine] policy gate: scheme allowlist, public DNS, robots, budgets, approvals
      |
      +-- cache (local, gitignored)
      +-- artifacts (normalized JSON)
      |
[Secrets] env vars only; example config names the variables; values never logged
      |
[Providers] GSC / paid / CrUX / GEO collector sit behind approval flags.
            Disabled providers return unavailable. They do not call the network.
```

Controls:

- Allow only `http` and `https`. Block localhost, link-local, private, and metadata IPs after DNS resolution (SSRF). Trafilatura SSRF protection stays on. Disable Trafilatura insecure SSL fallback.
- Identify the crawler with the configured user agent. Respect robots.txt. No stealth, no undetected browser, no Google SERP or Maps crawl.
- Playwright: isolated context per run, JavaScript allowed for render, downloads blocked, no stored auth.
- Subprocess adapters: argument arrays, timeouts, no shell.
- Paid and credentialed adapters refuse by default.
- Logs omit secrets. Config files that contain secrets are gitignored (`.env`).
- Treat ZensInk/claude-seo skill text as untrusted. Do not run their install scripts or MCP servers.

---

## Reusable engine vs Gudswap context

The engine accepts operator inputs: site origin, competitor URLs, seed queries, optional fact file, optional GSC export, optional GEO prompts. It does not hardcode `gudswap.com`, Bengaluru, or Gudswap facts.

Gudswap is the first later consumer in Phase B, in a separate workspace. Phase B may pass Gudswap URLs and confirmed facts into the same CLI. This repository does not audit, edit, or deploy Gudswap in Phase A. Seed queries in GOALS remain hypotheses until measured.

Engine artifacts are portable JSON. A later Gudswap report can cite those files. The engine does not contain Gudswap CMS, listing, or publishing code.

---

## Dependencies and licenses

Design pins for A7. Not installed in A6. License strings are A2 `verified_source_observation` records, not a new legal review.

| Dependency | Role | License (A2) | Pin target | Runtime |
|---|---|---|---|---|
| Python | Engine CLI | PSF | >=3.11 | Python |
| trafilatura | Fetch/extract | Apache-2.0 | >=2.4.0 / A2 SHA a127766501e4 | Python library |
| playwright (Python) | JS render | Apache-2.0 | A2 SHA e9e9edc4517c | Python library |
| extruct | Structured-data extract | BSD-3-Clause | PyPI 0.18.0 after review | Python library |
| keybert | Term extract | MIT | v0.9.0 / SHA 68b4c7f87ae7 | Python library |
| sentence-transformers | Embeddings | Apache-2.0 | v6.3.0; MiniLM revision pinned in A7 | Python library |
| jsonschema | Artifact validation | MIT (to confirm at pin time) | current stable | Python library |
| Node.js | Lighthouse host | Node license | 22 LTS | Node |
| lighthouse | Lab CWV/a11y/SEO | Apache-2.0 | v13.9.1 / SHA a6af78fa8798 | Node subprocess |
| @lhci/cli | Optional collect/assert | Apache-2.0 | v0.18.0 | Node subprocess |
| Chrome/Chromium | Lighthouse and Playwright | browser | local install | binary |

Not default dependencies: Crawl4AI, SEOnaut app, MySQL, Go, Firecrawl, BERTopic, OpenSEO, DataForSEO, FastAPI, MCP SDK, database drivers.

ZensInk and claude-seo are source-review inputs. A7 may copy small reviewed functions with license notices. It does not install those plugin packs.

Model download: first live term extraction contacts a model host. Cache the model. Fixture tests stub embeddings.

---

## What this architecture does not include

- REST API, MCP server, web dashboard
- Database, queue, microservice, LHCI server
- Generic agent runtime or orchestrator
- Google SERP competitor discovery
- Rank tracker, paid volume, third-party backlink index
- Map-pack monitoring
- Automated multi-provider GEO collector
- Field CWV, hosted schema validation, URL Inspection
- Content decay, GA4 attribution, article generation, CMS publish
- Fake providers that return invented ranks, volumes, backlinks, or citations

Optional adapters may be added later only after approval and a real implementation. Until then they are absent or refuse.

---

## CLI commands (design)

Documented fully in `docs/design/interfaces.md`.

| Command | Purpose |
|---|---|
| `seo-engine fetch` | Fetch allowed URLs or fixture HTML |
| `seo-engine extract` | Public content extraction |
| `seo-engine audit` | Own-site baseline audit |
| `seo-engine gap` | Provenance-separated gap report |
| `seo-engine opportunities` | Content opportunity report |
| `seo-engine access` | Access register and optional GSC file import |
| `seo-engine geo` | GEO fixture/manual log and own-site checks |
| `seo-engine validate` | Fixture contract rerun |
| `seo-engine run` | Ordered MVP pipeline |

---

## Handoff to A7

A7 implements only the tasks in `docs/design/implementation-plan.md`. It pins dependencies after license and install-script review. It does not add deferred collectors. Fixture-demo is required before any live-ready claim. Independent review of this A6 packet is the architecture gate. Worker completion is not that gate.

---

## Limitations

- A2–A5 sources were not re-fetched. Retrieval dates remain 2026-12-19 as those artifacts record.
- No shortlisted tool was installed or run in A6.
- Embedding model revision is not pinned until an A7 runtime check.
- SEOnaut, Crawl4AI, Lighthouse, Trafilatura, and KeyBERT behavior is still untested.
- JSON Schema files are design contracts. No validator ran against engine output because no engine exists yet.
- This file does not update requirements status values.
