# A2 — Open-source evaluation (consolidated)

- Task: `A2-T04`
- Phase: A2
- Goal IDs: E01, E04, E05, E06, E07, E08, E09, E10
- Retrieval date: 2026-12-19
- Worker: seo-research-worker
- Inputs: `research/opensource/partials/A2-T01-*`, `A2-T02-*`, `A2-T03-*`; `GOALS.md` Open-source projects register
- Method: reconcile the three partials against cited source evidence. Do not trust `status_claimed`. Re-check only disputed claims and the named sitemap / structured-data gaps. No clones. No installs. No paid APIs. No search-engine crawls. No runtime tests.
- Companion files: `research/opensource/evidence-register.yaml`, `research/opensource/shortlist.yaml`

Claim tags: `verified_source_observation`, `vendor_claim`, `community_anecdote`, `hypothesis`, `unavailable`. Missing metrics are `unknown`, not zero.

This evaluation does **not** claim that any project is production-ready. A2 did not run the tools.

---

## Task contract

**Objective.** Consolidate A2 partial research into one evaluation, an evidence register, and a machine-readable shortlist covering every mandatory OSS starting point.

**Allowed inputs.** GOALS.md OSS register; A2 prompt; the three partials; cited public sources only when a claim conflicted or a named sitemap/structured-data gap needed re-checking.

**Expected outputs.** This file, `evidence-register.yaml`, `shortlist.yaml`, `A2-T04.result.yaml`.

**Non-goals.** Community or commercial research; implementing tools; installing production dependencies; editing workflow state; paid APIs; Gudswap changes; search-engine crawling.

**Acceptance.** Every mandatory OSS reference has a verified finding or explicit access blocker. OpenSEO vs UpgradeSEO comparison is explicit. Shortlist records license, dependencies, APIs, costs, source coverage, fit, security, expected adaptation, reusable paths/interfaces, and rejected/deferred reasons. Remaining gaps are explicit. No production-readiness claim.

---

## Reconciliation rules used

1. Cited source files and API metadata outrank worker summaries and `status_claimed`.
2. Prefer thin reusable libraries/CLIs over full platforms when both cover a need.
3. Keep paid-data platforms as optional adapters, not free defaults.
4. Extracted page terms, search-demand fields, first-party Search Console rows, and measured rankings are different data types.
5. Packet-level shortlist recommendations are hypotheses until this consolidation.
6. At most two extra OSS candidates, and only if sitemap XML audit or automated structured-data validation remains uncovered after consolidation.

No factual conflict among the three partials required reversing a license, maintenance, or access finding. Decision conflicts were resolved with the rules above.

---

## Mandatory starting-point coverage

Every GOALS.md OSS starting point was publicly retrievable on 2026-12-19. No access blocker.

| Starting point | Canonical | Access | Consolidated decision |
|---|---|---|---|
| every-app/open-seo | https://github.com/every-app/open-seo | retrieved | optional_adapter |
| OpenSEO competitor-analysis skill | same repo, `plugins/openseo/skills/competitor-analysis/SKILL.md` | retrieved | optional_adapter |
| upgrade-ventures/upgradeseo | https://github.com/upgrade-ventures/upgradeseo | retrieved | defer |
| foverse/seoverse | https://github.com/foverse/seoverse | retrieved | reject |
| AgriciDaniel/claude-seo | https://github.com/AgriciDaniel/claude-seo | retrieved | shortlist |
| zubair-trabzada/geo-seo-claude | https://github.com/zubair-trabzada/geo-seo-claude | retrieved | defer |
| RankSpotAI/awesome-seo-agent-skills | https://github.com/RankSpotAI/awesome-seo-agent-skills | retrieved | defer |
| ZensInk/zens-ink-seo-package | https://github.com/ZensInk/zens-ink-seo-package | retrieved | shortlist |
| octopusOn/seo-keyword-research | https://github.com/octopusOn/seo-keyword-research | retrieved; docs stub | defer |
| towfiqi/serpbear | https://github.com/towfiqi/serpbear | retrieved | defer |
| StJudeWasHere/seonaut | https://github.com/StJudeWasHere/seonaut | retrieved | shortlist |
| unclecode/crawl4ai | https://github.com/unclecode/crawl4ai | retrieved | shortlist |
| mendableai/firecrawl | resolves to https://github.com/firecrawl/firecrawl | retrieved | defer |
| GoogleChrome/lighthouse | https://github.com/GoogleChrome/lighthouse | retrieved | shortlist |
| GoogleChrome/lighthouse-ci | https://github.com/GoogleChrome/lighthouse-ci | retrieved | shortlist |
| microsoft/playwright | https://github.com/microsoft/playwright | retrieved | shortlist |
| adbar/trafilatura | https://github.com/adbar/trafilatura | retrieved | shortlist |
| MaartenGr/KeyBERT | https://github.com/MaartenGr/KeyBERT | retrieved | shortlist |
| UKPLab/sentence-transformers | resolves to https://github.com/huggingface/sentence-transformers | retrieved | shortlist |
| MaartenGr/BERTopic | https://github.com/MaartenGr/BERTopic | retrieved | defer |

Canonical URL changes that are findings, not blockers:

- `https://github.com/mendableai/firecrawl` → `firecrawl/firecrawl` (`verified_source_observation`, A2-T02).
- `https://github.com/UKPLab/sentence-transformers` → `huggingface/sentence-transformers` (`verified_source_observation`, A2-T03).

---

## OpenSEO vs UpgradeSEO

This comparison is required. Evidence is from A2-T01 source inspection on 2026-12-19. Runtime accuracy is `unavailable`.

### Free vs provider-backed data

| Data need | OpenSEO | UpgradeSEO |
|---|---|---|
| Keyword ideas / volume / CPC | DataForSEO (or treg) required for SEO data. `verified_source_observation` from `docs/DATAFORSEO_API_KEY.md`. Prices ($1 trial credit, $50 minimum top-up, hosted $10/month, 28% hosted markup) are `vendor_claim`. | Autocomplete ideas with no volume by design; volume/CPC from Microsoft Ads or Google Ads free-tier keys. `verified_source_observation` from `docs/DATA_SOURCES.md`. README “bill is zero” is `vendor_claim`. |
| Competitor organic footprint | `get_ranked_keywords` / domain overview from a DataForSEO-style rank index. `verified_source_observation` (`catalog.ts`, competitor-analysis skill). | Common Crawl page inventory and titles/H1/slugs; Google Ads URL-seed associations when Ads is connected. `verified_source_observation`. |
| Rankings for a third-party domain | Provider-backed ranked keyword rows with rank, URL, volume, CPC. `verified_source_observation`. | Documented as unavailable. Position fields typed/returned null. `verified_source_observation`. |
| Own-site rankings | GSC when connected; otherwise third-party estimates. Skill text. `verified_source_observation`. | GSC required for `get_serp_results`; tool states it is not a live SERP and does not list competitors. `verified_source_observation`. |
| Backlinks | DataForSEO-backed tools. `verified_source_observation`. | Bing Webmaster for verified sites; third-party backlink counts documented unavailable. `verified_source_observation`. |
| Missing metrics | Not fully inspected in OpenSEO UI. `unavailable`. | Explicit null + reason, never zero. `verified_source_observation`. |

OpenSEO is a maintained MIT control plane over a paid SEO data provider. Self-host still pays DataForSEO. UpgradeSEO is a later MIT fork that replaces that provider with free sources and documents what those sources cannot answer. UpgradeSEO last code push was 2026-08-18; OpenSEO latest release `v0.1.36` was 2026-12-15.

### Do competitor terms equal ranking keywords?

**No.** UpgradeSEO’s own source says they must not be treated as equal. OpenSEO ranking rows are a different data type from extracted page terms.

- OpenSEO competitor-analysis skill tells the agent to call `get_ranked_keywords` for “exact keyword, URL, rank, intent, traffic, CPC, and SERP-type rows”. Those rows are ranking keywords from the paid index. The same skill says not to infer page/content patterns from keyword rows alone and to use SERP or `scrape_page` for page-level claims. `verified_source_observation`.
- OpenSEO MCP catalog registers `getRankedKeywordsTool` and `findSerpCompetitorsTool`. `verified_source_observation`.
- UpgradeSEO `competitorService.ts`: competitor analysis answers which keywords a competitor is **targeting**, read from published pages. It does **not** answer where they rank. `verified_source_observation`.
- UpgradeSEO `competitor-footprint.ts`: targeting footprint “is NOT a ranked-keyword list”; “what they RANK for → no free licensed source exists”. Phrases come from titles, H1s, and slugs. `verified_source_observation`.
- UpgradeSEO `freeDomainOverview.ts`: Google Ads URL-seed keywords “are keywords the domain TARGETS, not keywords it ranks for”; `position` is always null on free keyword rows. `verified_source_observation`.
- UpgradeSEO competitor-analysis `SKILL.md` still tells the agent to call `get_ranked_keywords`. UpgradeSEO MCP `server.ts` does not register `get_ranked_keywords` or `find_serp_competitors`. Skill text is stale relative to the free stack. `verified_source_observation`.
- UpgradeSEO `get_domain_keyword_suggestions` description still says it returns organic keywords a domain ranks for, including position, while free rows set `position: null`. Description and implementation disagree. `verified_source_observation`.

Engine implication for E05: extracted competitor terms, Ads associations, and measured rankings are three different data types. OpenSEO can supply measured third-party rankings only with paid DataForSEO approval. UpgradeSEO can supply free targeted/published terms and must not be cited as a ranking source.

Consolidation decision: OpenSEO stays an **optional paid adapter**, not a free default. UpgradeSEO is **deferred** as a platform because last code push is 2026-08-18 and skill/MCP copy still describes paid ranking tools. Reuse the target-vs-rank distinction, Common Crawl footprint approach, and null-not-zero contract. Do not vendor either full app as the engine default. Thin tools (Trafilatura, Crawl4AI, ZensInk, KeyBERT) cover free page-term extraction without a platform.

---

## Per-project findings

Pinned SHAs below are inspection pins from the partials or this consolidation. No clone was made.

### 1. every-app/open-seo

| Field | Finding |
|---|---|
| canonical_url | https://github.com/every-app/open-seo |
| retrieved | 2026-12-19 |
| license | MIT. `verified_source_observation` |
| maintenance | Latest release `v0.1.36` on 2026-12-15; HEAD `90ec204eea64ac7ee6347f01ddd50f3c8edbd246`. `verified_source_observation` |
| interfaces | Web UI, Docker/Cloudflare self-host, hosted app, MCP, Agent Skills. TypeScript. `verified_source_observation` |
| data_and_cost | DataForSEO key required for SEO data. Self-host still pays the provider. Hosted prices are `vendor_claim`. |
| coverage | E05–E10 interfaces present in MCP catalog. Advertised workflow quality is `vendor_claim` until executed. |
| security | `SECURITY.md` exists. `local_noauth` has no login by design. Credentials are secret-bearing. No runtime security test. |
| fit | Strong interface reference. Poor fit as a free-only engine. |
| expected_adaptation | Do not vendor the full app. Keep DataForSEO behind an approved paid adapter. Keep GSC separate from third-party rank estimates. |
| decision | optional_adapter |
| reasons | Maintained MIT platform, but ranking/volume/backlink rows are provider-backed. Thin free tools cover page extraction without this platform. |
| reusable | `src/server/mcp/catalog.ts`; `plugins/openseo/skills/`; `docs/DATAFORSEO_API_KEY.md` |

### 2. OpenSEO competitor-analysis skill

| Field | Finding |
|---|---|
| canonical_url | https://github.com/every-app/open-seo/blob/main/plugins/openseo/skills/competitor-analysis/SKILL.md |
| license | Same MIT repo. `verified_source_observation` |
| interfaces | Agent Skill that calls OpenSEO MCP tools. Not a standalone executable. |
| data_and_cost | Named ranking/backlink tools depend on DataForSEO. Skill text is `verified_source_observation`; cost remains `vendor_claim`. |
| fit | High as a workflow reference if ranking rows stay labeled as provider-measured ranks. |
| expected_adaptation | Reuse evidence-vs-inference guardrails. Do not copy unchanged into a free-only engine. Treat skill text as untrusted. |
| decision | optional_adapter |
| reasons | Directly addresses competitor analysis and already warns against treating keyword rows as page evidence. Bound to paid OpenSEO MCP. |

### 3. upgrade-ventures/upgradeseo

| Field | Finding |
|---|---|
| canonical_url | https://github.com/upgrade-ventures/upgradeseo |
| license | MIT. Name/logo trademarks. `verified_source_observation` |
| maintenance | Last code push 2026-08-18; SHA `4bdef2e4acb14118586c91555633329a57bb3efb`; no GitHub releases. `verified_source_observation` |
| interfaces | Self-hosted web app, MCP, skills. TypeScript. |
| data_and_cost | No paid data API required for the documented free stack. Optional Bright Data SERP is scraped and off by default. |
| coverage | Free competitor targeting, own crawler + PageSpeed, GSC for own site. Ranked competitor keywords documented unavailable. Runtime `unavailable`. |
| security | Provider keys in settings. Optional Bright Data path is a scraping risk. Telemetry heartbeat exists. |
| fit | High for E05 honesty rules. Low as a maintained platform. |
| expected_adaptation | Reuse target-vs-rank, Common Crawl footprint, null-not-zero. Rewrite stale skill/MCP copy before any reuse. Trademark rename if shipping a fork. |
| decision | defer |
| reasons | Best assigned example of free competitor-term extraction that refuses to call those terms rankings, but maintenance is stale and ranking language remains in skills/MCP. Prefer thin libraries plus the honesty contract over vendoring this platform. |
| reusable | `src/server/features/competitors/competitorService.ts`; `src/server/lib/free-seo/competitor-footprint.ts`; `src/server/features/domain/services/freeDomainOverview.ts`; `docs/DATA_SOURCES.md` |

A2-T01 recommended shortlist. This consolidation defers the platform and keeps the design rules. That is a decision reconciliation, not a factual reversal.

### 4. foverse/seoverse

| Field | Finding |
|---|---|
| canonical_url | https://github.com/foverse/seoverse (default branch `master`) |
| license | MIT; LICENSE copyright still Ben Senescu. `verified_source_observation` |
| maintenance | Last push 2026-11-04; SHA `4a73237d219ab1d538c7144966e8edc447bf3442`. |
| interfaces | README claims local app/MCP/skills. `.mcp.json` points `openseo` at `https://app.openseo.so/mcp`. |
| data_and_cost | README: DataForSEO optional but required for live SERP and backlinks. |
| fit | Low. OpenSEO derivative without an independent free data stack. |
| decision | reject |
| reasons | Not an independent platform. Hosted OpenSEO MCP default. Evaluate OpenSEO directly. |

### 5. AgriciDaniel/claude-seo

| Field | Finding |
|---|---|
| canonical_url | https://github.com/AgriciDaniel/claude-seo |
| license | MIT. `verified_source_observation` |
| maintenance | Release `v3.0.0` on 2026-12-14; HEAD `f599db7b1f4dbc3208ae0991792fc4b52181290a` on 2026-12-16. |
| interfaces | Claude Code plugin/skills, slash commands, Python scripts. README counts are `vendor_claim`. |
| data_and_cost | README: works without API keys; optional free Google APIs; optional paid DataForSEO/Firecrawl. `vendor_claim` for the free-core claim until executed. |
| coverage | Scripts directory listing on 2026-12-19 includes `sitemap_discovery.py`, `parse_html.py`, `schema_ecommerce_validate.py`, `schema_generate.py`. `verified_source_observation`. |
| security | `SECURITY.md` exists. Codex install does not load Claude Code guard hooks. `/seo publish` can commit/push after confirmation. Install scripts were not run. |
| fit | Good portable-script and checklist reference. Do not adopt Claude-only orchestration. |
| expected_adaptation | Extract scripts and checklists. Do not install the plugin or run `install.sh`. Keep paid extensions off unless approved. Separate GEO readiness scores from observed citations. |
| decision | shortlist |
| reasons | Maintained MIT pack. Re-check on 2026-12-19 verified sitemap XML audit code and JSON-LD parse/Product validation scripts that A2-T01 had left as vendor claims. |
| reusable | `scripts/sitemap_discovery.py`; `scripts/parse_html.py`; `scripts/schema_ecommerce_validate.py`; `scripts/schema_generate.py`; `skills/seo-schema/SKILL.md` |

A2-T04 re-check of sitemap/schema coverage (not in A2-T01 source inspection):

- `scripts/sitemap_discovery.py` discovers sitemaps from robots.txt and common paths, parses XML with entity/network/DTD protections, enforces 50 MiB / 50,000 URL protocol limits, and with `--expand` reports URL counts, lastmod quality, off-host entries, duplicates, and invalid locs. `verified_source_observation`. Runtime quality `unavailable`.
- `scripts/parse_html.py` extracts JSON-LD, flattens `@graph`, and reports `schema_invalid` for blocks that could not be used. `verified_source_observation`.
- `scripts/schema_ecommerce_validate.py` validates Product JSON-LD against Google merchant-listing field rules. It is Product-scoped, not a general schema.org validator. `verified_source_observation`.
- `skills/seo-schema/SKILL.md` instructs an agent to check required properties, Google rich-result types, deprecated types, and to use Rich Results Test / GSC inspect as live checks. That is skill text, not a verified standalone validator. `verified_source_observation` of the skill file; validation completeness `unavailable` until executed.

### 6. zubair-trabzada/geo-seo-claude

| Field | Finding |
|---|---|
| license | MIT |
| maintenance | `main` HEAD `989cae01e8ebbc42a9ec798eb9e7cb423f5ec89c` dated 2026-10-05. `pushed_at` 2026-12-19 is a `gh-pages` star-history bot commit. No GitHub releases. |
| data_and_cost | No paid SEO API required by README. GEO market table figures are unsourced `vendor_claim`. |
| fit | Partial E09 reference. Overlaps claude-seo GEO. Heuristic GEO Score is an estimate. |
| decision | defer |
| reasons | License acceptable and GEO checks relevant, but `main` has had no code commit since 2026-10-05, no release artifact, and claimed market metrics are unsourced. claude-seo covers overlapping GEO skill ground with more recent maintenance. Extras were not added for GEO because these starting points exist. |

### 7. RankSpotAI/awesome-seo-agent-skills

| Field | Finding |
|---|---|
| license | CC0-1.0 |
| maintenance | Latest commit 2026-12-14 is a bot star/date refresh. No releases. |
| interfaces | Markdown catalog. Not a CLI, MCP server, or skill runtime. |
| decision | defer |
| reasons | Useful discovery index. Not executable engine code. Re-verify any listed repo before reuse. Star/date columns drifted from live GitHub counts on 2026-12-19. |

### 8. ZensInk/zens-ink-seo-package

| Field | Finding |
|---|---|
| license | MIT. Ahrefs DR output requires attribution per skill text. |
| maintenance | CHANGELOG v1.4.13 on 2026-12-04; HEAD `b2b1b122997f1121e47f635bffc7ef2320f5dca0`. No GitHub Releases. |
| interfaces | Python CLI `zens-ink`, `python3 -m zens_ink.*`, Agent Skills, MCP stdio `python3 -m zens_ink.mcp`. README “zero third-party Python dependencies” is `vendor_claim`; source files for the named tools exist. `verified_source_observation` of `zens_ink/` listing on 2026-12-19. |
| data_and_cost | Core tools claimed to need no paid APIs. Optional free-tier keys: Bing Webmaster, Brave, Serper, Ahrefs DR, GSC. Rank/KD/volume tools that need those keys are not free ranking defaults. |
| coverage | `competitor_gap.py` fetches sitemap XML with regex `<loc>` extraction and compares URL topics, not rankings. `verified_source_observation`. `site_audit.py` docstring lists JSON-LD presence, sitemap orphan checks, robots, canonicals, and static HTML checks. Presence of JSON-LD is not schema.org validation. Runtime `unavailable`. |
| security | Optional keys in `.env`. MCP can run local tools. SKILL.md allows shell/file_write. |
| fit | Good thin-tool candidate for free keyword discovery, sitemap topic gaps, and static audits. |
| expected_adaptation | Read source before any later install. Pin commit. Label autocomplete, Bing volume, Serper ranks, and GSC positions by source. Do not treat KD/KGR as measured difficulty. Keep Pro features out of scope. Treat `competitor_gap` regex sitemap parsing as a topic inventory, not a protocol audit. |
| decision | shortlist |
| reasons | MIT, recently maintained, free-source CLI/MCP, competitor_gap is sitemap/content based. Needs source review before reuse. |

### 9. octopusOn/seo-keyword-research

| Field | Finding |
|---|---|
| license | Dual MIT OR Apache-2.0 in repo files; GitHub API reports Apache-2.0 only. |
| maintenance | Single docs commit 2026-10-18. Assigned repo contains README, screenshot, license files. No application source. No GitHub releases. |
| interfaces | README claims desktop + CLI; source pointed to `octopusOn/octopusOnPageSEO`. Assigned repo is a stub. |
| data_and_cost | README: optional DataForSEO, Serper, SerpApi, Yandex, Ads, GSC. SERP-overlap clustering needs ranking data. `vendor_claim`. |
| decision | defer |
| reasons | Assigned URL is accessible but has no source. Ranking/demand features depend on providers. Sibling repo was not an assigned shortlist candidate. |

### 10. towfiqi/serpbear

| Field | Finding |
|---|---|
| license | MIT |
| maintenance | Release `v3.1.2` on 2026-10-30. |
| interfaces | Next.js app, SQLite, Docker, built-in API, GSC, Google Ads. |
| data_and_cost | Ranking data from third-party SERP scrapers, paid SERP APIs, or user proxies. Volume needs Google Ads. Software license is free; ranking/volume data are not. |
| security | Stores scraper keys and Google credentials. CHANGELOG 3.1.1 fixed unauthenticated `/api/notify`. Proxy scraping of Google conflicts with this project’s no-search-engine-crawl boundary. Next.js 12 is an old major line. |
| decision | defer |
| reasons | Maintained rank-tracker shape, but usable ranks need scrapers, proxies, or paid APIs. GSC is the more policy-aligned E08 path and still needs account authorization. |

### 11. StJudeWasHere/seonaut

| Field | Finding |
|---|---|
| license | MIT |
| maintenance | Latest commit 2026-10-08; no GitHub releases. Default branch `main`. |
| interfaces | Go web app, MySQL, Docker Compose. No CLI/MCP observed. |
| data_and_cost | Crawls the target site over HTTP. No paid SEO API required for self-host. |
| coverage | HTML technical audit: status, redirects, canonicals, hreflang, robots, sitemap URL consistency, metadata, headings, links, duplication, TTFB. `go.mod` includes sitemap parsers `gopher-parse-sitemap` and `go-sitemap`. Re-check of `internal/issues/page` on 2026-12-19 still shows no JSON-LD/structured-data reporter. No LCP/INP/CLS. No JS renderer. |
| security | Default HTTP on port 9000. Sample Compose uses trivial MySQL passwords. Issue `#67` reports false positives; not reproduced. |
| fit | High for self-hosted HTML audits. Complements Lighthouse. |
| expected_adaptation | Thin wrapper around a pinned crawl. Treat TTFB as TTFB. Mark structured data, JS HTML, and CWV missing unless another tool supplies them. |
| decision | shortlist |
| reasons | MIT, real source, robots/sitemap-aware crawler, verified HTML issue taxonomy. Gaps remain for structured data, JS rendering, and CWV. |

### 12. unclecode/crawl4ai

| Field | Finding |
|---|---|
| license | Apache-2.0 |
| maintenance | Release `v0.9.6` on 2026-11-20; later `main` commits through 2026-12-14/18. |
| interfaces | Python library, CLI `crwl`, Docker REST, MCP. |
| data_and_cost | Self-hosted library needs no Cloud key. Cloud `/serp` is paid ranking data. `vendor_claim` for Cloud credits. |
| coverage | Page HTML/Markdown/headings/links; JS rendering. Not an SEO auditor. `check_robots_txt` defaults to False. Source includes `GoogleSearchCrawler` that requests `google.com/search`. |
| security | `SECURITY.md` documents critical Docker API issues fixed through v0.9.6. Stealth/undetected modes conflict with respectful crawling. |
| fit | High for fetching public page content, including JS-rendered pages. |
| expected_adaptation | Pin `>=0.9.6`. Set `check_robots_txt=True`. Bound depth/page count. Disable stealth. Refuse the Google-search crawler. Keep Cloud `/serp` off unless paid-API approval exists. |
| decision | shortlist |
| reasons | Apache-2.0, active, JS rendering, multiple interfaces. Policy constraints must be adapter defaults. |

### 13. mendableai/firecrawl → firecrawl/firecrawl

| Field | Finding |
|---|---|
| license | Core AGPL-3.0; JS SDK MIT. |
| maintenance | `main` commits through 2026-12-18. Latest GitHub release `v2.11.0` is 2026-06-19. |
| interfaces | Cloud API, Local binary, self-host server, SDKs, MCP. |
| data_and_cost | Local scrape/crawl/map can run locally. Cloud credits and search are hosted. Local may fall back to Cloud unless `FIRECRAWL_CLOUD=off`. `vendor_claim` for credit amounts. |
| security | `SELF_HOST.md`: default self-hosted API is unauthenticated. |
| decision | defer |
| reasons | Overlaps Crawl4AI. AGPL core, Cloud coupling, unauthenticated self-host default, and heavier operations make it a weaker default than Apache-2.0 Crawl4AI plus Trafilatura. |

### 14. GoogleChrome/lighthouse

| Field | Finding |
|---|---|
| license | Apache-2.0 |
| maintenance | Release `v13.9.1` on 2026-12-19. |
| interfaces | CLI, Node module, JSON/HTML/CSV. Node 22 LTS or later per README. |
| data_and_cost | Local Chrome run. No paid API. Lab metrics are not field CrUX. |
| coverage | LCP, INP, CLS; SEO audits including robots.txt, canonical, crawlability. `robots-txt.js` does not fetch sitemap XML. `structured-data` is a manual audit. Agentic `llms-txt` / `ard-schema` are experimental page checks. |
| security | Generates HTTP traffic to the target. `--extra-headers` can include cookies. Root `SECURITY.md` 404 on 2026-12-19. |
| decision | shortlist |
| reasons | Official lab performance/SEO auditor with JSON output. Sitemap XML and automated structured-data gaps are covered or narrowed by other shortlisted tools, not by Lighthouse itself. |

### 15. GoogleChrome/lighthouse-ci

| Field | Finding |
|---|---|
| license | Apache-2.0 |
| maintenance | Release `v0.18.0` on 2026-12-17; upgrades to Lighthouse 13.9.0; `ws` advisory bump. |
| interfaces | `@lhci/cli` collect/assert/upload; optional `@lhci/server`. |
| data_and_cost | Local Lighthouse runs. Temporary public upload can expose reports. |
| decision | shortlist |
| reasons | Official repeatable wrapper. Default to local filesystem storage. LHCI server is optional. |

### 16. microsoft/playwright

| Field | Finding |
|---|---|
| license | Apache-2.0 |
| maintenance | Release `v1.66.1` on 2026-12-18. |
| interfaces | Library, Test, CLI, MCP. JS/Python/.NET/Java. |
| data_and_cost | Local browsers. No paid API. Browser binaries were not installed in A2. |
| coverage | Rendered HTML, mobile emulation, screenshots. Not an SEO auditor and does not compute CWV by itself. |
| security | `SECURITY.md` points to MSRC. Isolate contexts; do not store credentials in artifacts. |
| decision | shortlist |
| reasons | Needed for JS-rendered audit and extraction. Prefer library API. Do not crawl search engines. |

### 17. adbar/trafilatura

| Field | Finding |
|---|---|
| license | Apache-2.0 (pre-v1.8.0 was GPLv3+). |
| maintenance | Release `v2.4.0` on 2026-11-23; commit 2026-12-15. |
| interfaces | Python API, CLI, optional localhost extraction API. Sitemap/feed/crawl modes. |
| data_and_cost | Local extraction of public pages. No paid API. |
| coverage | Main text, metadata, optional links. `spider.py` honors robots.txt and crawl-delay. Not a technical auditor. No JS renderer in core deps. |
| security | `SSRF_PROTECTION` on; `INSECURE_SSL_FALLBACK` on by default. |
| decision | shortlist |
| reasons | Thin Apache-2.0 extractor with robots-aware crawl. Pair with Playwright/Crawl4AI when JS rendering is required. |

### 18. MaartenGr/KeyBERT

| Field | Finding |
|---|---|
| license | MIT |
| maintenance | Latest GitHub release `v0.9.0` on 2025-02-07; `master` commits through 2026-11-25. |
| interfaces | Python `KeyBERT().extract_keywords`. Optional KeyLLM/OpenAI path. |
| data_and_cost | Local embeddings after model download. KeyLLM is a paid external API and stays out of scope without approval. |
| coverage | Content terms from supplied text. Not rankings or volume. |
| decision | shortlist |
| reasons | Direct E05 term extraction. Disable KeyLLM. Do not present scores as difficulty or rank. |

### 19. UKPLab/sentence-transformers → huggingface/sentence-transformers

| Field | Finding |
|---|---|
| license | Apache-2.0 |
| maintenance | Release `v6.3.0` on 2026-11-11; commit 2026-12-18. |
| interfaces | Python `SentenceTransformer.encode`, similarity, clustering examples. |
| data_and_cost | Local inference after model download. README “15,000+” models is `vendor_claim`. |
| decision | shortlist |
| reasons | Shared embedding backbone for KeyBERT. Record the canonical URL change. Pin one default model revision. |

### 20. MaartenGr/BERTopic

| Field | Finding |
|---|---|
| license | MIT |
| maintenance | Release `v0.17.4` on 2025-12-03; latest `master` commit 2026-08-27. `pushed_at` 2026-12-18 reflects a non-master branch. |
| interfaces | Python topic modeling; default sentence-transformers, UMAP, HDBSCAN, c-TF-IDF. Optional OpenAI representation. |
| decision | defer |
| reasons | Capable clustering library, but heavier stack and slower `master` cadence. KeyBERT plus sentence-transformers cover the first E05 slice. Revisit in A5/A6 if topic maps are required. |

---

## Extra candidate

A2-T03 left sitemap XML audit and automated structured-data validation as named gaps and declined extras so sibling packets could close them.

After consolidation and re-check:

- **Sitemap XML audit is no longer uncovered.** Lighthouse still does not fetch sitemap XML. SEOnaut uses sitemaps during crawl and checks sitemap URLs against noindex/blocked/non-canonical pages. Trafilatura and ZensInk can fetch/parse sitemap URLs. claude-seo `scripts/sitemap_discovery.py` implements protocol-oriented sitemap XML audit (`--expand` statistics, size/URL limits, lastmod quality, duplicates). That is verified source, not a runtime test. No sitemap extra was added.
- **Automated structured-data validation remains only partly covered.** Lighthouse is manual. SEOnaut has no JSON-LD reporter. ZensInk checks JSON-LD presence on built HTML. claude-seo parses JSON-LD, flags unusable blocks, and has a Product-only merchant validator plus agent skill instructions. None of the mandatory starting points is a general multi-syntax extractor/validator equivalent to schema.org or Google Rich Results Test.

One extra was inspected for the structured-data gap. A second extra was not added.

### scrapinghub/extruct (extra)

| Field | Finding |
|---|---|
| canonical_url | https://github.com/scrapinghub/extruct |
| retrieved | 2026-12-19 |
| license | BSD-3-Clause. LICENSE file and GitHub API SPDX. `verified_source_observation` |
| maintenance | Created 2015-10-26. Not archived. Default branch `master`. Latest commit `d24f5414fd32c874989492ebd04cb1deb6d7d04e` on 2026-10-15. API `pushed_at` 2026-10-15. GitHub `releases/latest` 404. PyPI current version `0.18.0` uploaded 2024-11-08. `extruct/VERSION` reads `0.18.0`. Open issues+PRs 56. Stars 992 at retrieval (popularity only). |
| interfaces | Python `extruct.extract(...)`; optional CLI `extruct` requiring the `cli` extra (`requests`). `setup.py` Python `>=3.8`. |
| dependencies | lxml, lxml-html-clean, rdflib>=6.0.0, pyrdfa3, mf2py, w3lib, html-text>=0.5.1, jstyleson. |
| data_and_cost | Local extraction from supplied HTML. No paid API. CLI fetch uses the operator’s network. |
| coverage | Extracts Microdata, JSON-LD, Microformat, Open Graph, experimental RDFa, Dublin Core. This is extraction, not schema.org vocabulary validation and not Google rich-result eligibility. |
| security | Parses untrusted HTML. No `SECURITY.md` fetched in this budget (`unavailable`). CLI fetch needs the same URL allowlisting as other fetchers. |
| fit | Thin library for E06 structured-data extraction across syntaxes Lighthouse does not parse. |
| expected_adaptation | Pin commit `d24f5414fd32c874989492ebd04cb1deb6d7d04e` or PyPI 0.18.0 after review. Feed HTML already obtained by Playwright/Trafilatura/Crawl4AI. Label output as extracted structured data. Keep schema.org/Google validation as a later check or hosted validator, recorded separately. |
| decision | shortlist |
| reasons | Named structured-data gap remained after mandatory-list consolidation. BSD-3, long-lived extraction library, no paid data. Does not by itself close Google rich-result validation. |
| evidence_urls | https://api.github.com/repos/scrapinghub/extruct ; https://raw.githubusercontent.com/scrapinghub/extruct/master/LICENSE ; https://raw.githubusercontent.com/scrapinghub/extruct/master/setup.py ; https://raw.githubusercontent.com/scrapinghub/extruct/master/extruct/VERSION ; https://raw.githubusercontent.com/scrapinghub/extruct/master/README.rst ; https://pypi.org/pypi/extruct/json ; https://api.github.com/repos/scrapinghub/extruct/commits?per_page=3 |

Runtime extraction quality is `unavailable`. A2 did not install or run extruct.

Other sitemap tools seen during gap search (`advertools`, `ultimate-sitemap-parser`, immature 2026 validators) were **not** added: sitemap XML audit was already covered by a mandatory starting point, and the extra budget is reserved for uncovered named gaps.

---

## Consolidated shortlist

Default free path (thin libraries/CLIs and bounded audit tools):

- Trafilatura, Crawl4AI, Playwright — fetch and extract public pages
- SEOnaut, Lighthouse, Lighthouse CI — HTML audit and lab performance
- KeyBERT, sentence-transformers — page-term extraction and embeddings
- ZensInk — free-source CLI for ideas, sitemap topic gaps, static audit
- claude-seo — portable scripts/skills for sitemap XML audit, JSON-LD parse, GEO/local checklists
- extruct — extra; multi-syntax structured-data extraction

Optional adapters, not free defaults:

- OpenSEO and its competitor-analysis skill — paid DataForSEO ranking/backlink rows

Deferred:

- UpgradeSEO (stale platform; keep honesty rules)
- geo-seo-claude, awesome-seo-agent-skills
- OctopusOn keyword stub, SerpBear, Firecrawl, BERTopic

Rejected:

- SEOVerse

Machine-readable records, including rejected/deferred reasons, are in `shortlist.yaml`.

---

## Capability coverage vs E05–E10

| Need | Default coverage after consolidation | Remaining gap |
|---|---|---|
| E05 page terms / competitors | Trafilatura, Crawl4AI, Playwright, KeyBERT, ZensInk competitor_gap, UpgradeSEO honesty rules | Free discovery of search competitors from Google SERPs. Paid OpenSEO/DataForSEO only with approval. |
| E05 clustering | KeyBERT + sentence-transformers; ZensInk lexical cluster claimed | BERTopic deferred. Clustering quality untested. |
| E06 HTML audit | SEOnaut, Lighthouse, ZensInk site_audit | JS rendering needs Playwright or Crawl4AI. Field CWV/CrUX unknown. |
| E06 sitemaps | claude-seo sitemap_discovery.py; SEOnaut crawl consistency; ZensInk local sitemap parse | Runtime audit quality untested. |
| E06 structured data | claude-seo parse_html + Product validator; ZensInk presence check; extruct extraction | General schema.org / Google rich-result validation remains incomplete. Hosted validators in GOALS.md are research inputs, not OSS dependencies. |
| E07 planning | claude-seo and ZensInk claimed briefs/QC | Runtime quality untested. |
| E08 ranks / GSC / backlinks / local | GSC connectors named in several READMEs; SerpBear deferred | Free policy-safe third-party rank and volume data. Backlinks without a paid provider. Local listing monitoring. |
| E09 GEO | claude-seo `/seo geo` starting point; geo-seo-claude deferred; Lighthouse agentic checks experimental | Repeatable multi-provider citation observation. GEO scores are estimates until measured. |
| E10 interfaces | CLIs and Python/Node libraries preferred; MCP present on several tools | MCP only where later justified. No production adapters exist yet. |

E04 matrix work belongs to A5. This file only records reuse/defer/reject evidence.

---

## Remaining gaps

1. Free, policy-safe Google ranking and search-volume data. No mandatory project supplies this without Ads/GSC accounts, paid SERP APIs, or search-engine scraping.
2. General automated structured-data validation against schema.org and Google rich-result rules. Extraction and partial checks exist; Rich Results Test / validator.schema.org remain hosted research inputs.
3. Field Core Web Vitals / CrUX. Lighthouse lab metrics are not field data.
4. JS-rendered HTML inside SEOnaut. Pair with Playwright or Crawl4AI.
5. Third-party backlink indexes without a paid provider.
6. Repeatable multi-provider GEO citation monitoring. Skill packs estimate citability; they were not executed.
7. Local listing / map-pack monitoring. claude-seo claims local/maps commands; runtime `unavailable`.
8. Runtime reliability, extraction quality, and security of every shortlisted tool. A2 ran none of them.
9. OctopusOn sibling source repo `octopusOn/octopusOnPageSEO` was not fully evaluated.
10. Firecrawl AGPL reuse and Local-only sufficiency were not legally reviewed.

Missing optional measurements stay `unknown`.

---

## Limitations

- No runtime execution, clone, install, paid API, or search-engine crawl.
- Partial `status_claimed: PASS` values were ignored.
- GitHub HTML pages were incomplete in the partials; API and raw files were used.
- Star counts are snapshots, not quality evidence.
- `open_issues_count` includes pull requests.
- A2-T04 re-checked only gap-related source files and extra-candidate metadata.
- claude-seo schema skill instructions were read; they were not executed.
- extruct GitHub Releases API returned 404; version taken from PyPI and `VERSION`.
- No project is production-ready on this evidence.

## Access blockers

None for the 20 mandatory starting points. Extra candidate scrapinghub/extruct was also publicly retrievable. GitHub Releases 404 for extruct, ZensInk, geo-seo-claude, SEOnaut, and OctopusOn is a missing release artifact, not an access blocker.
