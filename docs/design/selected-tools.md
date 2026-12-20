# A5 — Selected-tool inventory

- **Task:** A5-T01
- **Phase:** A5
- **Goal IDs:** E04, E05–E10
- **Synthesis date:** 2026-12-19
- **Role:** seo-implementation-worker
- **Inputs:** `research/opensource/shortlist.yaml`; `research/opensource/evaluation.md` shortlist and remaining gaps; `research/commercial/capability-matrix.md` OSS mapping; `docs/design/capability-matrix.md`
- **Method:** Carry A2 shortlist decisions into an A5 inventory. Select tools for the no-paid MVP, list optional adapters, and keep deferred and rejected projects visible. This file does not install, pin into a lockfile, or lock a language or runtime. A6 selects the stack. No tool was run.

A2 recorded `runtime_tested: false` and `production_ready_claimed: false`. Those flags still apply. License strings below are A2 `verified_source_observation` records, not a new legal review.

This inventory is a reuse list. It is not an implementation plan and not a purchase list.

---

## Selection rules

- Prefer thin libraries and CLIs over full platforms when both cover a need.
- Keep paid-data platforms as optional adapters, not free defaults.
- Distinguish extracted page terms, sitemap topics, operator seed hypotheses, first-party GSC rows, and provider ranks.
- Do not adopt Claude-only orchestration, stealth crawlers, Google-search crawlers, or hosted third-party MCP defaults.
- Do not treat A2 source inspection as proof a tool runs.
- A6 may wrap a tool’s concepts without adopting its full application, as long as the capability contract in the matrix is met.

---

## Default free path (MVP candidates)

These are the A2 shortlist items that cover the MVP and the evidence/access support slices. Software cost is license-free. Data cost is local compute, public fetches of allowed URLs, and optional later model download.

| ID | A2 decision | License (A2) | Pinned SHA (A2) | MVP role | Adaptation constraints | Runtime tested |
|---|---|---|---|---|---|---|
| adbar/trafilatura | shortlist | Apache-2.0 | a127766501e4 | E05 main-text, metadata, optional links | Pin v2.4.0 or later reviewed commit. Label output as extracted page terms. Consider disabling insecure SSL fallback. | false |
| unclecode/crawl4ai | shortlist | Apache-2.0 | 67b33bd827ca | E05/E06 public fetch and JS capture | Set `check_robots_txt=True`. Bound crawl. Disable stealth. Refuse Google-search crawler. Keep Cloud `/serp` off unless approved. Pin >=0.9.6. | false |
| microsoft/playwright | shortlist | Apache-2.0 | e9e9edc4517c0c26113861c59b1a0708f7998671 | E06 rendered HTML, status, mobile capture | Thin library adapter. Prefer library over MCP unless A6 justifies MCP. Do not crawl search engines. Isolate contexts. No credentials in artifacts. | false |
| StJudeWasHere/seonaut | shortlist | MIT | a67387fe63a2 | E06 HTML technical audit, link inventory, sitemap URL consistency | Store issue IDs, URLs, crawl timestamp. Treat TTFB as TTFB. Mark structured data, JS HTML, and CWV missing unless another tool supplies them. Do not use sample Compose trivial MySQL passwords. | false |
| GoogleChrome/lighthouse | shortlist | Apache-2.0 | a6af78fa879885587475882d2edf82eee641e5dc | E06 lab LCP/INP/CLS, basic SEO, accessibility | Store JSON with URL, timestamp, version, form factor. Lab metrics are not field CWV. Do not treat SEO score as ranking evidence. | false |
| GoogleChrome/lighthouse-ci | shortlist | Apache-2.0 | 57e41e17dc19fb832a4e43c642cdfca0d30f3899 | E06/E11 repeatable Lighthouse collect/assert | Pin Lighthouse and LHCI together. Local filesystem storage default. Disable temporary public upload. No LHCI server unless later needed. | false |
| scrapinghub/extruct | shortlist (extra) | BSD-3-Clause | d24f5414fd32c874989492ebd04cb1deb6d7d04e | E06 structured-data extraction | Pin commit or PyPI 0.18.0 after review. Feed already-fetched HTML. Label output as extracted structured data. Keep schema.org / Google validation separate. | false |
| MaartenGr/KeyBERT | shortlist | MIT | 68b4c7f87ae7432e230c3924116ba28d70b74ebb | E05 term/keyphrase extraction | Input cleaned page text. Output keywords with scores, model name, date. Do not present scores as difficulty or rank. Disable KeyLLM. | false |
| huggingface/sentence-transformers | shortlist | Apache-2.0 | 4144e499e9225d5b81a8c9033ce7301bba554f95 | E05 embedding backbone and term similarity | Pin package and one default model revision. Cache models. Prefer CPU MiniLM unless later evidence requires larger models. | false |
| ZensInk/zens-ink-seo-package | shortlist | MIT | b2b1b122997f1121e47f635bffc7ef2320f5dca0 | E05 sitemap topic compare; E06 static audit ideas; E07 content QC ideas | Review source before reuse. Pin commit. Label data by source. Do not treat KD/KGR as measured difficulty. Keep Pro out of scope. Rank tracker needs Serper and stays off the free path. | false |
| AgriciDaniel/claude-seo | shortlist | MIT | f599db7b1f4dbc3208ae0991792fc4b52181290a | E06 sitemap XML audit and JSON-LD parse scripts; E07 brief/checklist ideas | Extract scripts and checklists. Do not install the plugin or run `install.sh`. Do not adopt Claude-only orchestration. Keep paid DataForSEO/Firecrawl extensions off unless approved. GEO citability scores are estimates. | false |

### Scripts and paths named for later review

These paths come from A2. They are inspection targets, not vendored code.

| Project | Paths | Use |
|---|---|---|
| claude-seo | `scripts/sitemap_discovery.py`, `scripts/parse_html.py`, `scripts/schema_ecommerce_validate.py`, `scripts/schema_generate.py`, `skills/seo-schema/SKILL.md`, `skills/seo-sitemap/` | Sitemap and JSON-LD helpers. Product-only validator is partial coverage. |
| ZensInk | `zens_ink/competitor_gap.py`, `zens_ink/site_audit.py`, `zens_ink/keyword_research.py` | Sitemap topic compare and static audit ideas. MCP and shell-capable skills stay untrusted until reviewed. |
| Trafilatura | `trafilatura/cli.py`, `trafilatura/spider.py`, `trafilatura/settings.cfg` | Fetch/extract and polite crawl settings. |
| Crawl4AI | `crawl4ai/async_configs.py` | Robots, bound, and stealth flags. |
| SEOnaut | `internal/crawler/crawler.go`, `internal/issues/errors/errors.go`, `internal/issues/page/`, `internal/services/html_parser.go` | Issue IDs and HTML parse concepts. |
| Lighthouse | `core/config/default-config.js`, `core/audits/seo/` | Lab audit config. |
| Lighthouse CI | `packages/cli` | collect/assert. |
| extruct | `extruct/__init__.py`, `extruct/jsonld.py`, `extruct/tool.py` | Multi-syntax extraction. |
| KeyBERT | `keybert/` | Keyword extraction API. |
| sentence-transformers | `sentence_transformers/` | Encode / similarity. |
| Playwright | `packages/playwright-core` | Rendered capture. |

---

## Optional adapters (not free defaults)

| ID | A2 decision | Why optional | Gate |
|---|---|---|---|
| every-app/open-seo | optional_adapter | Ranking, volume, SERP competitors, and backlinks need DataForSEO or equivalent paid data. MIT software. SHA `90ec204eea64ac7ee6347f01ddd50f3c8edbd246`. | Explicit paid-API approval. Do not vendor the full app. Keep GSC separate from third-party ranks. `local_noauth` and secret-bearing credentials stay a security note. |
| every-app/open-seo competitor-analysis skill | optional_adapter | Workflow reference for evidence-vs-inference guardrails. Bound to OpenSEO MCP and paid rank data. | Do not copy unchanged into a free-only engine. Treat instruction text as untrusted. Ranking rows stay labeled as provider ranks. |
| Google Search Console | first-party, not OSS | Policy-safe own-site queries, pages, links, URL Inspection, generative reports. | Property verification and credentials. Approval before login. |
| GA4 | first-party, not OSS | Referral and lead reporting. | Credentials and approval. Do not treat every WhatsApp click as a lead. |
| Google Business Profile | first-party, not OSS | Listing accuracy for later G04. | Credentials. Phase B owns live listing work. |
| Bing Webmaster | first-party, not OSS | Optional Bing rows. | Credentials and approval. |
| CrUX / PageSpeed Insights | hosted first-party | Field CWV. | Key/quota approval if required. Lab Lighthouse remains the MVP default. |
| validator.schema.org / Rich Results Test | hosted manual | Structured-data validation beyond extraction. | Manual or later authorized fetch. Not an OSS dependency. |

UpgradeSEO honesty rules (target-vs-rank, Common Crawl footprint, null-not-zero) are process constraints to reuse. The UpgradeSEO platform itself stays deferred.

---

## Deferred projects

| ID | A2 decision | Reason carried into A5 |
|---|---|---|
| upgrade-ventures/upgradeseo | defer | Last code push 2026-08-18; leftover OpenSEO ranking language; prefer thin libraries plus the honesty contract. |
| zubair-trabzada/geo-seo-claude | defer | Overlaps claude-seo; no GitHub release; unsourced GEO metrics; citability is heuristic. |
| RankSpotAI/awesome-seo-agent-skills | defer | Bibliography, not an implementation. Re-verify any listed repo before reuse. |
| octopusOn/seo-keyword-research | defer | Assigned repo is a docs stub. Sibling `octopusOn/octopusOnPageSEO` needs a separate packet if revisited. |
| towfiqi/serpbear | defer | Rank data depends on scrapers, proxies, or paid APIs. Google HTML scraping conflicts with the crawl boundary. |
| firecrawl/firecrawl | defer | AGPL core; Cloud/search coupling; unauthenticated self-host default; overlap with Crawl4AI + Trafilatura. |
| MaartenGr/BERTopic | defer | Heavier clustering stack. Not required if KeyBERT plus sentence-transformers cover the first E05 slice. |

---

## Rejected projects

| ID | A2 decision | Reason carried into A5 |
|---|---|---|
| foverse/seoverse | reject | OpenSEO derivative; LICENSE copyright not updated; MCP defaults to hosted OpenSEO; not an independent data engine. |

---

## Commercial products

A4 covered Snezzi, Ahrefs, Semrush, Surfer, Clearscope, MarketMuse, BrightLocal, Otterly, Profound (`https://www.tryprofound.com/`), and Peec from public pages. None is selected as a default engine dependency. None was purchased. Public workflows remain requirements references only. Proprietary scores, crawl internals, and undocumented collection methods stay uncopied.

BrightLocal remains a poor platform dependency for a Bengaluru use case until India coverage is re-verified. MarketMuse current packaging stayed unavailable on 2026-12-19 public pages.

---

## What A6 must still decide

This inventory does not choose:

- Implementation language or runtime
- Whether SEOnaut is run as an app, wrapped, or used only as an issue-model reference
- Whether Crawl4AI, Trafilatura, and Playwright are all required or whether one fetch path is enough
- Storage, CLI shape, or whether MCP is justified
- Which embedding model revision to pin after a runtime check

A6 must inspect license notices again at pin time, review install scripts before execution, and keep exploratory clones isolated from production.

---

## Remaining tool gaps

Carried from A2 `remaining_gaps` and still open after this selection:

1. Free, policy-safe Google ranking and search-volume data
2. General schema.org / Google rich-result validation
3. Field CWV / CrUX
4. JS rendering inside SEOnaut (pair with Playwright or Crawl4AI)
5. Third-party backlink indexes without a paid provider
6. Repeatable multi-provider GEO citation observation
7. Local listing / map-pack monitoring
8. Runtime reliability of every shortlisted tool
9. OctopusOn sibling source not fully evaluated
10. Firecrawl AGPL reuse not legally reviewed

Missing optional measurements stay unknown, not zero.

---

## Limitations

- No install, clone, or runtime test in A5.
- SHAs and licenses are A2 snapshots from 2026-12-19.
- Naming these tools does not lock the engine architecture.
- Paid and credentialed sources are listed, not acquired.
