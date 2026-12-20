# A2-T02 — Keyword/SERP, crawler, and extraction projects

- **Task:** A2-T02
- **Phase:** A2
- **Retrieval date:** 2026-12-19
- **Role:** seo-research-worker
- **Goal IDs:** E01, E04, E05, E06, E08, E10 (packet); coverage also mapped against E05–E10
- **Method:** Public GitHub API, LICENSE, README, release, issue, and selected source files. No production installs, no untrusted scripts, no paid APIs, no search-engine crawls, no clones.
- **Clone note:** Public source files were sufficient. No isolated clones were created.

Claim tags used: `verified_source_observation`, `vendor_claim`, `hypothesis`, `unavailable`.

GitHub HTML landing pages returned incomplete star counts through the fetch tool. Maintenance, license, and identity claims below use the GitHub REST API and raw repository files instead.

Data-type rule used throughout: **extracted page terms** (titles, headings, body text, on-page keywords) are not **ranking/SERP data**, and neither is **search-demand data** (volume, CPC, difficulty). Paid provider requirements are recorded separately from software license cost.

---

## Task contract

**Objective.** Evaluate the six mandatory OSS keyword/SERP, crawler, and extraction projects.

**Allowed inputs.** GOALS.md Open-source projects register; A2 prompt; CODING_GUIDELINES.md; assigned GitHub repositories and their license/README/release/issue pages. Extra pages used only where the assigned repo pointed elsewhere, the canonical URL moved, or license/source location could not be determined from the assigned page.

**Expected outputs.** This evaluation partial and `A2-T02.result.yaml`.

**Non-goals.** Final A2 `evaluation.md` / `shortlist.yaml`; workflow state edits; production dependency installation; community or commercial research; crawling search engines.

---

## Coverage snapshot vs E05–E10

| Project | E05 terms/clusters | E06 audit | E07 planning | E08 ranks/GSC | E09 GEO | E10 interfaces |
|---|---|---|---|---|---|---|
| octopusOn/seo-keyword-research | vendor-claimed clustering/mapping; SERP overlap needs provider data | none in assigned repo | vendor-claimed briefs/mapping | vendor-claimed SERP clustering via APIs | vendor GEO wording only | vendor-claimed desktop + CLI; assigned repo has no source |
| towfiqi/serpbear | keyword ideas from Ads/GSC, not page-term extraction | none | none | rank tracking via SERP scrapers/APIs; GSC | none | Next.js app, built-in API, Docker |
| StJudeWasHere/seonaut | word counts and duplicate-content hashes only | strong HTML technical audit; no LCP/INP/CLS; no JSON-LD checks observed | none | none | none | self-hosted Go web app + Docker; MySQL |
| unclecode/crawl4ai | page HTML/Markdown/headings/links; optional LLM extract | JS rendering capture; not a full SEO auditor | none | Cloud `/serp` is paid ranking data; library Google-search crawler is out of policy | none as a GEO monitor | Python library, CLI `crwl`, Docker REST, MCP |
| mendableai/firecrawl (canonical `firecrawl/firecrawl`) | page Markdown/HTML/links | crawl/map; not a full SEO auditor | none | Cloud search is not a substitute for measured ranks | none as a GEO monitor | Cloud API, Local binary, self-host server, SDKs, MCP |
| adbar/trafilatura | main text, headings, metadata, optional links | sitemap/feed discovery and polite crawl; not a technical auditor | none | none | none | Python API, CLI, optional localhost extraction API |

None of the six projects supplies free, policy-safe Google ranking or search-volume data.

---

## 1. octopusOn/seo-keyword-research

| Field | Finding |
|---|---|
| canonical_url | https://github.com/octopusOn/seo-keyword-research |
| retrieved | 2026-12-19 |
| license | Dual MIT OR Apache-2.0 (README + LICENSE-MIT + LICENSE-APACHE). GitHub API reports Apache-2.0 only. |
| decision | **defer** |

**maintenance.** `verified_source_observation`: public, not archived, default branch `main`, created 2026-10-18. Latest commit `5a62720ed4c9` dated 2026-10-18T19:06:41Z, message `docs: program page, screenshot and licences`. API `pushed_at` 2026-10-18T19:06:43Z; `updated_at` 2026-12-13T10:37:38Z. Stars 4, forks 1, open issues 0. Top-level files: `LICENSE-APACHE`, `LICENSE-MIT`, `README.md`, `screenshot.jpg`. GitHub releases page: “There aren’t any releases here”. Issues page: no results. Language field is null.

**interfaces.** `vendor_claim` from assigned README: desktop installers and a CLI named `octopuson-keywords` with `import`, `cluster`, and `export`. Assigned repository contains no CLI, desktop, or library source. README states source lives in https://github.com/octopusOn/octopusOnPageSEO.

**data_and_cost.** `vendor_claim`: README says the product is “100% free and open source” and also that Search APIs are optional via DataForSEO, Serper, SerpApi, Yandex, or prepaid OctopusOn credits. Keyword ideas are described as coming from Google Ads Keyword Planner, Search Console, Wordstat, autocomplete, and imports. Clustering by wording is described as free; clustering by search results needs top-10 SERP data. Sibling README (`octopusOnPageSEO`) states free Google/Yandex suggestion endpoints are off until switched on with a terms warning, and that SERP rankings come only from APIs (Yandex Search API, DataForSEO, Serper, SerpApi, or a custom provider). Those sibling statements are vendor claims about a different repository.

**coverage_vs_E05_E10.**
- E05: vendor-claimed keyword ideas, SERP-overlap clustering, intent, mapping, cannibalisation, and briefs. Assigned repo has no source to verify those features. SERP-overlap clustering is ranking/SERP data, not extracted page terms. Volume/difficulty/CPC are search-demand fields and require providers.
- E06: none in the assigned repo.
- E07: vendor-claimed content briefs and page mapping.
- E08: vendor-claimed competitor/SERP clustering; no Search Console measurement was verified in the assigned repo.
- E09: README mentions GEO visibility in AI answers; no evaluation method was present in the assigned repo.
- E10: claimed desktop + CLI; assigned repo is documentation-only.

**security.** Assigned repo has no runtime. Sibling README claims API keys live in the system keychain. That claim was not verified in source during this packet. Autocomplete/suggestion endpoints, if enabled, would query search-engine suggestion services and need a terms review.

**fit.** Low as an engine dependency from the assigned URL. The assigned repository is a release/docs stub without source or GitHub releases. Keyword clustering that uses SERP overlap is not free ranking data. A desktop Tauri suite is a heavier reuse path than a library adapter.

**expected_adaptation.** Do not wrap the assigned stub. If later revisited, inspect `octopusOn/octopusOnPageSEO` keyword CLI only after a separate packet, pin a commit, and keep lexical clustering (page/list terms) separate from provider SERP/volume fields. Paid APIs need explicit approval.

**reasons.** Assigned repo is accessible but contains no application source and no releases. README points to another repository. Ranking and demand features depend on paid or account-backed providers. Immature assigned-repo maintenance (single docs commit in October 2026). Defer rather than reject because the sibling source repo exists and may be evaluated later; it is not an assigned shortlist candidate here.

**evidence_urls.**
- https://github.com/octopusOn/seo-keyword-research
- https://api.github.com/repos/octopusOn/seo-keyword-research
- https://raw.githubusercontent.com/octopusOn/seo-keyword-research/main/README.md
- https://raw.githubusercontent.com/octopusOn/seo-keyword-research/main/LICENSE-MIT
- https://raw.githubusercontent.com/octopusOn/seo-keyword-research/main/LICENSE-APACHE
- https://github.com/octopusOn/seo-keyword-research/releases
- https://github.com/octopusOn/seo-keyword-research/issues
- https://api.github.com/repos/octopusOn/octopusOnPageSEO
- https://raw.githubusercontent.com/octopusOn/octopusOnPageSEO/main/README.md
- https://raw.githubusercontent.com/octopusOn/octopusOnPageSEO/main/Cargo.toml

**claim tags.** License files and empty source tree: `verified_source_observation`. “100% free”, clustering speed, and CLI examples: `vendor_claim`. Sibling keyword/SERP implementation details: `vendor_claim`. Whether sibling binaries match the README: `unavailable` (not built or run).

---

## 2. towfiqi/serpbear

| Field | Finding |
|---|---|
| canonical_url | https://github.com/towfiqi/serpbear |
| retrieved | 2026-12-19 |
| license | MIT (`LICENSE` copyright 2022 Amruth Pillai; API SPDX MIT) |
| decision | **defer** |

**maintenance.** `verified_source_observation`: public, not archived, default branch `main`, created 2022-11-24. Latest release `v3.1.2` published 2026-10-30T16:38:48Z. Latest commit `414ec8e441b1` dated 2026-10-30T15:57:22Z, message `chore(release): 3.1.2`. API `pushed_at` 2026-10-30T15:57:54Z; `updated_at` 2026-12-19T09:22:20Z. Stars 2221, forks 333, open issues+PRs 80. CHANGELOG 3.1.2 is a startup bugfix; 3.1.1 required authentication for `/api/notify`. Open PRs updated through 2026-12-17 include a Firecrawl SERP-provider proposal (`#365`) and a residential-proxy scraper proposal (`#367`). Those PRs are unmerged as of retrieval.

**interfaces.** `verified_source_observation`: Next.js app, SQLite, Docker image `towfiqi/serpbear`. `package.json` version `3.1.2`, scripts include `dev`, `build`, `start`, `cron`. README documents a built-in API, email notifications, PWA, Google Ads, and Search Console. `pages/api/` includes `keywords`, `refresh`, `searchconsole`, `adwords`, `ideas`, `volume`, `settings`, `cron`. Homepage: https://docs.serpbear.com/

**data_and_cost.** `verified_source_observation`: README “How it Works” states the app uses third-party scrapers (ScrapingAnt, ScrapingRobot, SearchApi, SerpApi, HasData) or user proxy IPs to scrape Google results. `scrapers/index.ts` registers scrapingRobot, scrapingAnt, serpapi, serply, spaceserp, proxy, searchapi, valueSerp, serper, hasdata, crazyserp. README cost table (vendor-stated prices, not independently priced on 2026-12-19) lists paid SERP APIs and marks spaceserp, scrapingant, and scrapingrobot as “Doesn’t work Anymore”. Keyword research/volume is described as requiring a Google Ads account. Search Console integration is described as showing visits/impressions for tracked keywords. Software license is free; ranking and volume data are not.

**coverage_vs_E05_E10.**
- E05: keyword ideas from Ads/site content are demand/account data, not extracted competitor page terms. No page-term extractor was observed.
- E06: none.
- E07: none.
- E08: primary fit. Rank positions are SERP observations only if a scraper/API succeeds. GSC visits/impressions are first-party search-performance data, distinct from scraped ranks. Backlinks, brand mentions, and local pack were not verified as built-in (issue `#363` “Feature/map pack local results” is closed; implementation was not inspected).
- E09: none.
- E10: self-hosted app + HTTP API. Not a thin library.

**security.** Stores scraper API keys, Google Ads/GSC credentials, SMTP settings, and login secrets. CHANGELOG 3.1.1 fixed unauthenticated `/api/notify`. Proxy scraping of Google is a terms and abuse risk. Residential-proxy PR `#367` would increase that risk if merged. Next.js 12 is an old major line (`package.json` `"next": "^12.3.4"`); vulnerability status was not independently audited.

**fit.** Useful E08 rank-tracker shape, MIT, maintained through October 2026. Ranking data is not free. Google HTML scraping via proxies conflicts with this project’s “do not crawl search engines” boundary. Paid SERP APIs need explicit approval. GSC is the more policy-aligned E08 path and still needs account authorization.

**expected_adaptation.** Do not adopt the proxy/Google-scrape path. If A5 later approves a paid SERP provider or GSC, a thin adapter could import ranks or GSC rows with provenance. Keep scraped/API ranks labeled as ranking data, Ads volumes as demand data, and page terms from a separate extractor.

**reasons.** Maintained MIT rank tracker with GSC and a documented API, but usable ranking data depends on SERP scrapers, proxies, or paid APIs. Free scrapers listed in the README are marked non-working. Defer pending provider-cost and policy decisions rather than shortlist as a default engine component.

**evidence_urls.**
- https://github.com/towfiqi/serpbear
- https://api.github.com/repos/towfiqi/serpbear
- https://raw.githubusercontent.com/towfiqi/serpbear/main/README.md
- https://raw.githubusercontent.com/towfiqi/serpbear/main/LICENSE
- https://raw.githubusercontent.com/towfiqi/serpbear/main/CHANGELOG.md
- https://raw.githubusercontent.com/towfiqi/serpbear/main/package.json
- https://raw.githubusercontent.com/towfiqi/serpbear/main/scrapers/index.ts
- https://api.github.com/repos/towfiqi/serpbear/contents/scrapers/services
- https://api.github.com/repos/towfiqi/serpbear/contents/pages/api
- https://api.github.com/repos/towfiqi/serpbear/releases/latest
- https://github.com/towfiqi/serpbear/issues

**claim tags.** License, scrapers list, API routes, release, Next.js version: `verified_source_observation`. SERP-provider prices and “Doesn’t work Anymore”: `vendor_claim`. Current success rate of remaining scrapers: `unavailable` (not run).

---

## 3. StJudeWasHere/seonaut

| Field | Finding |
|---|---|
| canonical_url | https://github.com/StJudeWasHere/seonaut |
| retrieved | 2026-12-19 |
| license | MIT (`LICENSE` copyright 2022 SEOnaut; API SPDX MIT) |
| decision | **shortlist** |

**maintenance.** `verified_source_observation`: public, not archived, default branch `main` (README clone URL still uses `master` in one place; API default is `main`). Created 2022-03-02. Latest commit `a67387fe63a2` dated 2026-10-08T08:52:57Z, message `Fix issues conditional`. API `pushed_at` 2026-10-08T08:57:11Z; `updated_at` 2026-12-16T21:09:56Z. Stars 891, forks 162, open issues+PRs 17. Latest GitHub release: 404 / none. Open issues include `#67` (2026-12-11) false positives on third-party resources and bot-blocked links, and `#62` srcset URL parsing. README badge points at GitHub Actions `test.yml`.

**interfaces.** `verified_source_observation`: Go web app, MySQL, Docker Compose, image `ghcr.io/stjudewashere/seonaut:latest`. README recommends Docker; default listen port 9000 HTTP. Hosted instance claimed at https://seonaut.org (`vendor_claim`). `go.mod` module `github.com/stjudewashere/seonaut`, Go 1.25.0, dependencies include `htmlquery`, MySQL driver, `robotstxt`, sitemap parsers. No CLI/MCP observed in README or top-level tree.

**data_and_cost.** `verified_source_observation`: crawls the target website over HTTP. No paid SEO API is required for a self-hosted crawl. Hosted seonaut.org pricing was not inspected. Crawl traffic is to the audited site, not to a search engine.

**coverage_vs_E05_E10.**
- E05: `html_parser.go` counts words and hashes body content. That is page-content measurement, not keyword demand or rankings. No clustering or competitor discovery.
- E06: strong partial technical audit. `internal/issues/errors/errors.go` defines checks for 30x/40x/50x, redirect chains/loops, titles, descriptions, H1/heading order, canonicals (including HTML vs header mismatch), hreflang, robots `noindex`/`nofollow`, robots.txt blocks, sitemaps vs noindex/blocked/non-canonical URLs, orphan pages, duplicate titles/descriptions/content, internal links, images/alt, viewport, TTFB, timeouts, and security headers. `crawler.go` respects robots.txt unless `IgnoreRobotsTxt` is set, discovers sitemaps from robots.txt or `/sitemap.xml`, and records TTFB. `html_parser.go` parses HTML responses; `go.mod` has no browser/JS renderer. Page-issue source files observed: canonical, content, headings, hreflang, images, indexability, links, pagination, status, viewport, TTFB, and others. No `structured-data` / JSON-LD reporter file was present in `internal/issues/page`. No LCP, INP, or CLS constants were present in `errors.go`. Accessibility coverage observed is limited (alt text, viewport), not a full a11y audit.
- E07: none beyond issue lists.
- E08: none.
- E09: none.
- E10: self-hosted UI. Adapter would need export/API inspection later; README does not document a first-class CLI.

**security.** Crawler issues HTTP requests to the target site. README warns default HTTP on port 9000 and recommends HTTPS via reverse proxy. Default Docker Compose sample uses trivial MySQL passwords (`root` / `seonaut`); that is an example, not a production config. Issue `#67` reports false positives on third-party and bot-blocked links. Session cookies use gorilla securecookie (`go.mod`).

**fit.** High for self-hosted HTML technical SEO audits covering crawlability, status, redirects, canonicals, robots, sitemaps, metadata, headings, and links. Incomplete for JS rendering, structured data, and Core Web Vitals. Complements Lighthouse (A2-T03) rather than replacing it.

**expected_adaptation.** Thin wrapper around a pinned self-hosted crawl that stores issue IDs, URLs, and crawl timestamp. Treat TTFB as TTFB, not LCP. Mark structured data, JS-rendered HTML, LCP/INP/CLS, and field CWV as missing unless another tool supplies them. Do not treat issue counts as ranking evidence. Review default credentials and HTTPS before any shared deployment.

**reasons.** MIT, real Go source, robots/sitemap-aware crawler, and a verified issue taxonomy covering most E06 HTML checks. Gaps remain for structured data, JS rendering, and CWV. Shortlist as an audit candidate with those gaps explicit.

**evidence_urls.**
- https://github.com/StJudeWasHere/seonaut
- https://api.github.com/repos/StJudeWasHere/seonaut
- https://raw.githubusercontent.com/StJudeWasHere/seonaut/master/README.md
- https://raw.githubusercontent.com/StJudeWasHere/seonaut/main/LICENSE
- https://raw.githubusercontent.com/StJudeWasHere/seonaut/main/go.mod
- https://raw.githubusercontent.com/StJudeWasHere/seonaut/main/internal/issues/errors/errors.go
- https://raw.githubusercontent.com/StJudeWasHere/seonaut/main/internal/services/html_parser.go
- https://raw.githubusercontent.com/StJudeWasHere/seonaut/main/internal/crawler/crawler.go
- https://api.github.com/repos/StJudeWasHere/seonaut/contents/internal/issues/page
- https://github.com/StJudeWasHere/seonaut/issues
- https://api.github.com/repos/StJudeWasHere/seonaut/releases/latest

**claim tags.** License, crawler robots/sitemap behavior, issue constants, HTML parser fields, missing CWV/JSON-LD reporters: `verified_source_observation`. Hosted seonaut.org: `vendor_claim`. Runtime crawl quality: `unavailable` (not run). Issue `#67` false-positive report: community issue title, not independently reproduced.

---

## 4. unclecode/crawl4ai

| Field | Finding |
|---|---|
| canonical_url | https://github.com/unclecode/crawl4ai |
| retrieved | 2026-12-19 |
| license | Apache-2.0 (API SPDX; README; `pyproject.toml`) |
| decision | **shortlist** |

**maintenance.** `verified_source_observation`: public, not archived, default branch `main`, created 2024-05-09. Latest release `v0.9.6` published 2026-11-20T09:46:52Z. Latest commit `67b33bd827ca` dated 2026-12-14T10:19:53Z. API `pushed_at` 2026-12-18T15:13:49Z. Stars 89176, forks 9337, open issues+PRs 417. Issues updated 2026-12-18 include extraction and Docker bugs. `SECURITY.md` lists supported line 0.9.x and a long advisory history fixed through v0.9.6.

**interfaces.** `verified_source_observation`: Python package `Crawl4AI`, requires Python >=3.10. CLI entry point `crwl`. README documents `AsyncWebCrawler`, Docker server on port 11235, REST routes `/md`, `/html`, `/crawl`, MCP for a self-hosted server, and optional LLM extraction. `pyproject.toml` dependencies include Playwright, patchright, playwright-stealth, LiteLLM fork `unclecode-litellm`, and package data `crawlers/google_search/*.js`.

**data_and_cost.** `verified_source_observation`: self-hosted library/Docker needs no Crawl4AI Cloud key. README states Cloud is a hosted API with 1,000 free credits/month and paid plans; Cloud adds `/search`, `/serp`, and `/answer`. Library crawl output is fetched page content. Cloud `/serp` is ranking/SERP data and is a paid/hosted provider path. LLM extraction needs a model provider unless using Cloud extract.

**coverage_vs_E05_E10.**
- E05: fetches public pages and returns HTML, cleaned HTML, Markdown, headings, links, and optional CSS/XPath/LLM JSON. Extracted headings and body terms are page terms, not rankings or volume. Deep crawl, sitemap/Common Crawl URL seeding, and link extraction support competitor page collection after URLs are known. Competitor discovery from Google SERPs is not a free library feature.
- E06: can capture JS-rendered HTML, screenshots, status, and links. Not a technical SEO auditor: no verified robots/canonical/sitemap issue taxonomy comparable to SEOnaut. `check_robots_txt` defaults to **False** in `async_configs.py` (`check_robots_txt: bool = False`). Docs say that if robots.txt cannot be fetched, crawling is allowed.
- E07: Markdown/fit-markdown can feed briefs; no planning engine.
- E08: library does not track ranks. Source file `crawl4ai/crawlers/google_search/crawler.py` implements `GoogleSearchCrawler` that requests `https://www.google.com/search?q=...` and extracts organic results. That is search-engine crawling and is out of this project’s allowed methods. Cloud `/serp` is a paid ranking API.
- E09: none as a citation monitor.
- E10: strong adapter surface (Python, CLI, Docker, MCP).

**security.** `SECURITY.md` documents critical Docker API issues fixed in 0.8.7–0.9.6, including unauthenticated API, hook RCE, SSRF, and a 0.8.6 LiteLLM supply-chain replacement. v0.9.6 is the current supported line. Docker README says endpoints need `CRAWL4AI_API_TOKEN`. Stealth mode and undetected-browser adapters are documented to bypass bot detection; those modes conflict with respectful crawling. `fake-useragent` is a dependency. Library hooks can execute code if misused.

**fit.** High for fetching and extracting public page content, including JS-rendered pages, as an E05/E06 input. Must not be used to crawl Google. Robots checks must be turned on in any adapter. Prefer library use over exposing the Docker API.

**expected_adaptation.** Pin `>=0.9.6`. Adapter should set `check_robots_txt=True`, bound crawl depth/page count, disable stealth/undetected modes, and refuse the Google-search crawler. Store URL, fetch time, status, robots decision, and extracted Markdown/headings as page terms. Keep Cloud `/serp` and `/search` off unless a later paid-API approval exists. Mark JS rendering as observed HTML after render, distinct from rankings.

**reasons.** Apache-2.0, active maintenance, JS rendering, Markdown/heading extraction, and multiple interfaces. Security history requires a pinned current release. Policy constraints: robots default off; bundled Google SERP crawler; stealth/anti-bot options.

**evidence_urls.**
- https://github.com/unclecode/crawl4ai
- https://api.github.com/repos/unclecode/crawl4ai
- https://raw.githubusercontent.com/unclecode/crawl4ai/main/README.md
- https://raw.githubusercontent.com/unclecode/crawl4ai/main/LICENSE
- https://raw.githubusercontent.com/unclecode/crawl4ai/main/pyproject.toml
- https://raw.githubusercontent.com/unclecode/crawl4ai/main/SECURITY.md
- https://raw.githubusercontent.com/unclecode/crawl4ai/main/crawl4ai/async_configs.py
- https://raw.githubusercontent.com/unclecode/crawl4ai/main/crawl4ai/crawlers/google_search/crawler.py
- https://api.github.com/repos/unclecode/crawl4ai/contents/crawl4ai/crawlers/google_search
- https://api.github.com/repos/unclecode/crawl4ai/releases/latest
- https://docs.crawl4ai.com/api/parameters/
- https://docs.crawl4ai.com/advanced/advanced-features/
- https://github.com/unclecode/crawl4ai/issues

**claim tags.** License, robots default, GoogleSearchCrawler URL construction, release, SECURITY.md advisories: `verified_source_observation`. Cloud credit amounts and `/serp` “true ranks”: `vendor_claim`. Extraction quality on live sites: `unavailable` (not run).

---

## 5. mendableai/firecrawl

| Field | Finding |
|---|---|
| canonical_url | Assigned https://github.com/mendableai/firecrawl resolves to https://github.com/firecrawl/firecrawl |
| retrieved | 2026-12-19 |
| license | Core AGPL-3.0 (`LICENSE` is GNU Affero GPL v3; API SPDX AGPL-3.0). README: SDKs and some UI components MIT. JS SDK `apps/js-sdk/firecrawl/package.json` license MIT, package name still `@mendable/firecrawl-js`. |
| decision | **defer** |

**maintenance.** `verified_source_observation`: GitHub API for `mendableai/firecrawl` returns `full_name` `firecrawl/firecrawl`. Public, not archived, default branch `main`, created 2024-04-15. Latest commit `29c815d941a3` dated 2026-12-18T23:05:51Z. API `pushed_at` 2026-12-18T23:07:23Z. Stars 221858, forks 11679, open issues+PRs 1023. Latest GitHub release `v2.11.0` published 2026-06-19T15:09:30Z, older than recent `main` commits. Issues updated 2026-12-18 include self-host, Local, and SDK bugs.

**interfaces.** `vendor_claim` / README: Firecrawl Cloud API, Firecrawl Local binary (`firecrawl-local` scrape/crawl/map, localhost API on port 3002), self-hosted server in `apps/api`, SDKs, CLI, MCP. README table: Local does scrape/crawl/map/batch; Search, Alexandria, Interact, Agent, and Monitor are Cloud features. Self-host `SELF_HOST.md`: Compose runs API, workers, Playwright, Redis, RabbitMQ, NuQ PostgreSQL; default API is unauthenticated; SSRF/proxy hardening is the operator’s job.

**data_and_cost.** README: Cloud keyless mode claims 1,000 free credits/month; Cloud otherwise uses paid credits. Local scrape/crawl/map can run on the user’s machine. README: a Local scrape that fails may fall back to Firecrawl Cloud unless `FIRECRAWL_CLOUD=off`. Search is a Cloud feature. Self-host shifts cost to infrastructure. Cloud search results plus page Markdown are not the same as measured Google ranks for a tracked domain.

**coverage_vs_E05_E10.**
- E05: scrape/crawl/map can collect public page Markdown, HTML, and links. Extracted page text is page content, not rankings or volume. Competitor discovery via Cloud search is a hosted search feature, not a verified Google rank tracker.
- E06: can crawl a site and return page content. Not a technical SEO auditor with canonical/robots/CWV issue taxonomy. README: “By default, Firecrawl respects robots.txt directives.”
- E07: none as a planner.
- E08: Cloud search is not Search Console or a documented rank tracker.
- E09: none as a multi-provider citation monitor.
- E10: broad interfaces, including MCP. AGPL on the server is a reuse constraint for a networked engine service.

**security.** `SELF_HOST.md` states the default self-hosted API is unauthenticated, Compose defines no persistent volumes, and proxy use needs SSRF blocking of private/metadata IPs. Issue `#6530` (open PR at retrieval) is about detecting Cloudflare challenges. Local MCP issue `#6390` reports leftover Chrome processes. Cloud fallback can send target URLs to Firecrawl Cloud by default from Local.

**fit.** Capable crawler/extractor, actively developed. Overlaps Crawl4AI. AGPL-3.0 on the core server, Cloud-default product direction, large open-issue count, and operationally heavy self-host make it a weaker default than Apache-2.0 Crawl4AI plus Trafilatura. Revisit if AGPL is acceptable and Local-only mode is proven sufficient.

**expected_adaptation.** If later un-deferred: pin a commit, prefer Local or self-host with `FIRECRAWL_CLOUD=off`, add authentication, keep Cloud search unused without approval, and treat Markdown as page content. Legal review of AGPL network-service obligations would be required before embedding the server.

**reasons.** Canonical URL moved. Active project with scrape/crawl interfaces. Deferred because of AGPL core license, Cloud/search coupling, self-host security defaults, and overlap with shortlisted Apache-2.0 crawlers.

**evidence_urls.**
- https://github.com/mendableai/firecrawl
- https://api.github.com/repos/mendableai/firecrawl
- https://github.com/firecrawl/firecrawl
- https://raw.githubusercontent.com/firecrawl/firecrawl/main/README.md
- https://raw.githubusercontent.com/firecrawl/firecrawl/main/LICENSE
- https://raw.githubusercontent.com/firecrawl/firecrawl/main/SELF_HOST.md
- https://raw.githubusercontent.com/firecrawl/firecrawl/main/apps/js-sdk/firecrawl/package.json
- https://api.github.com/repos/firecrawl/firecrawl/releases/latest
- https://github.com/firecrawl/firecrawl/issues

**claim tags.** Canonical redirect, AGPL LICENSE text, MIT SDK package.json, SELF_HOST unauthenticated default, release date: `verified_source_observation`. 1,000 free credits, robots.txt default, Local vs Cloud feature table: `vendor_claim`. Runtime scrape quality: `unavailable` (not run).

---

## 6. adbar/trafilatura

| Field | Finding |
|---|---|
| canonical_url | https://github.com/adbar/trafilatura |
| retrieved | 2026-12-19 |
| license | Apache-2.0 (`LICENSE`; `pyproject.toml`; README). README: versions prior to v1.8.0 were GPLv3+. |
| decision | **shortlist** |

**maintenance.** `verified_source_observation`: public, not archived, default branch `master`, created 2019-04-08. Latest release `v2.4.0` published 2026-11-23T17:53:37Z. Latest commit `a127766501e4` dated 2026-12-15T17:49:44Z. API `pushed_at` 2026-12-15T17:49:46Z. Stars 7353, forks 552, open issues+PRs 53. Issues updated 2026-12-18 include extraction and proxy bugs. `pyproject.toml` classifier: Development Status Production/Stable; Python >=3.10.

**interfaces.** `verified_source_observation`: Python package and CLI entry point `trafilatura = trafilatura.cli:main`. CLI supports `--URL`, `--input-file`, `--sitemap`, `--feed`, `--crawl`, `--explore`, `--json`, `--markdown`, `--with-metadata`, `--links`. `--api` serves an extraction API on localhost (default port 8080). README documents `fetch_url` and `extract`. Homepage: https://trafilatura.readthedocs.io

**data_and_cost.** `verified_source_observation`: downloads public pages and extracts text locally. No paid API is required. Optional `--archived` can query the Internet Archive. Core dependencies in `pyproject.toml`: certifi, charset_normalizer, courlan, htmldate, lxml, urllib3. No search-volume or SERP provider.

**coverage_vs_E05_E10.**
- E05: primary fit for extracting main text, titles, metadata, optional headings/structure, comments, links, and tables from HTML. Output is extracted page content. It does not measure rankings, search volume, or difficulty. Focused crawl (`spider.py`) stays on one site; it does not discover search competitors from a SERP.
- E06: sitemap/feed discovery and polite crawling. `spider.py` fetches `/robots.txt`, uses `RobotFileParser`, honors crawl-delay, and skips disallowed URLs. Not a technical auditor for canonicals, status-code reports, or CWV. No JS renderer in core dependencies.
- E07: extracted text can feed later briefs; no planner.
- E08: none.
- E09: none.
- E10: library + CLI + optional localhost API. Strong thin-adapter surface.

**security.** `settings.cfg`: `SSRF_PROTECTION = on` (blocks non-public IPs); `INSECURE_SSL_FALLBACK = on` (retries without certificate verification after SSL error); `SLEEP_TIME = 5.0`; `MAX_REDIRECTS = 2`. Issue `#1242` reports HTTP proxy URLs mishandled as SOCKS. Local `--api` bind behavior should be treated as localhost-only until verified. Extraction of untrusted HTML is the intended use; adapters should still bound download size (`MAX_FILE_SIZE = 20000000`).

**fit.** High for E05 page-text and metadata extraction with a permissive license, CLI, and robots-aware crawler. Pair with a JS renderer when pages need rendering. Does not replace SEOnaut or Lighthouse.

**expected_adaptation.** Pin `v2.4.0` or a later reviewed commit. Adapter: fetch or accept HTML, extract JSON with metadata, record URL, date, extractor version, and license. Label output as extracted page terms. Keep rankings and demand fields absent/unavailable. Consider disabling `INSECURE_SSL_FALLBACK` in engine config. Use sitemap/crawl modes only with request budgets and robots compliance already present in `spider.py`.

**reasons.** Apache-2.0, long maintenance history, current 2026 releases, CLI/library interfaces, robots.txt handling in the crawler, and no paid data dependency. Limitations: static HTML extraction, incomplete heading bugs reported in issues, no SERP or CWV features.

**evidence_urls.**
- https://github.com/adbar/trafilatura
- https://api.github.com/repos/adbar/trafilatura
- https://raw.githubusercontent.com/adbar/trafilatura/master/README.md
- https://raw.githubusercontent.com/adbar/trafilatura/master/LICENSE
- https://raw.githubusercontent.com/adbar/trafilatura/master/pyproject.toml
- https://raw.githubusercontent.com/adbar/trafilatura/master/trafilatura/cli.py
- https://raw.githubusercontent.com/adbar/trafilatura/master/trafilatura/spider.py
- https://raw.githubusercontent.com/adbar/trafilatura/master/trafilatura/settings.cfg
- https://api.github.com/repos/adbar/trafilatura/releases/latest
- https://github.com/adbar/trafilatura/issues

**claim tags.** License, CLI flags, robots/crawl-delay logic, SSRF default, release: `verified_source_observation`. README benchmark and “widely used” lists: `vendor_claim`. Live extraction quality: `unavailable` (not run). Issue titles about heading extraction: community reports, not reproduced.

---

## Data-type distinctions

| Data type | What it is | Where it appeared in this packet |
|---|---|---|
| Extracted page terms | Titles, headings, body text, word counts, on-page links from fetched HTML | Trafilatura extract; Crawl4AI Markdown/headings; Firecrawl Markdown; SEOnaut titles/H1/word counts |
| Ranking/SERP data | Position of a URL/domain on a search results page | SerpBear scrapers/APIs; OctopusOn SERP-overlap clustering and SERP Checker claims; Crawl4AI `GoogleSearchCrawler` and Cloud `/serp` |
| Search-demand data | Volume, CPC, difficulty, Ads ideas | SerpBear Google Ads volume; OctopusOn Keyword Planner/DataForSEO/Wordstat claims |
| First-party search performance | Queries, clicks, impressions for a verified property | SerpBear Search Console integration (vendor/docs); not independently connected |

Competitor terms on a ranking page are not the queries that page ranks for. This packet did not crawl search engines and did not call paid APIs.

---

## Extra candidates

No extra projects were added. This packet’s job was the six assigned repositories.

Named gaps after inspecting the six:

1. **Free, policy-safe rank and volume data.** SerpBear and OctopusOn ranking/volume features need SERP APIs, Ads accounts, or search-engine scraping. Gap remains for E08 unless GSC or an approved paid provider is added later.
2. **Structured-data validation.** SEOnaut page reporters inspected here did not include JSON-LD/schema checks.
3. **JS rendering vs HTML audit.** SEOnaut parses HTTP HTML; Crawl4AI can render JS but is not an SEO auditor.

**Hypothesis:** A5 should treat rank/volume as provider-backed or GSC-backed, and should not expect these six projects to supply free Google SERP data.

---

## Shortlist recommendation from this packet only

| Decision | Projects |
|---|---|
| shortlist | SEOnaut, Crawl4AI, Trafilatura |
| defer | OctopusOn SEO Keyword Research, SerpBear, Firecrawl |
| reject | none |
| extras | none |

This is a packet-level recommendation, not the phase shortlist.

---

## Limitations

- Runtime behavior was not tested. No installs, crawls, SERP lookups, or paid API calls.
- GitHub `open_issues_count` includes pull requests.
- HTML GitHub pages were incomplete; API and raw files were used.
- OctopusOn assigned repo has no source; sibling repo was inspected only enough to confirm source location, license, and vendor data-source claims.
- Firecrawl Cloud pricing pages were not fetched; credit claims are from the README.
- SerpBear provider prices were not re-checked on vendor sites.
- SEOnaut export/API surface was not fully mapped.
- Crawl4AI Cloud `/serp` was not called.
- Issue backlogs were sampled, not triaged.

## Access blockers

None of the six assigned repositories was missing. All were publicly accessible on 2026-12-19.

Notes that are not access blockers:
- `octopusOn/seo-keyword-research` is accessible but contains no application source; README points to `octopusOn/octopusOnPageSEO`.
- `https://github.com/mendableai/firecrawl` resolves to canonical `https://github.com/firecrawl/firecrawl`.
- SEOnaut and OctopusOn assigned keyword repo have no GitHub releases (`releases/latest` 404).
