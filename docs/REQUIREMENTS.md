# Requirements traceability

Every `E-`, `G-` and `N-` requirement ID from [GOALS.md](../GOALS.md) is listed here. IDs are stable. This table does not add priorities beyond the brief.

Status values: `NOT_STARTED`, `IN_PROGRESS`, `PASS`, `FAIL`, `BLOCKED`.

A0–A9 engine work is complete. Fixture MVP tools exist. Live, paid, and credentialed paths remain limited as documented. `E10` and `E12` close with the A9 handoff.

## Engine requirements (Phase A)

| ID | Requirement summary | Intended phase | Acceptance evidence | Status |
|---|---|---|---|---|
| E01 | Evaluate relevant OSS projects on source, license, maintenance, coverage, reliability, interfaces, data accuracy, cost and integration effort. Clone only shortlisted projects, isolated from production. | A2 | Research artifact with per-project evaluation fields, shortlist, and isolation notes for any clone | `PASS` |
| E02 | Collect community evidence and practical case studies, including failures. Record URLs, dates, evidence quality, reproducibility and applicability. | A3 | Community findings with cited URLs/dates and explicit anecdote vs verified-outcome labels | `PASS` |
| E03 | Analyze public capabilities of commercial SEO/GEO tools, especially Snezzi; identify comparable OSS techniques; do not copy proprietary implementations or claim undocumented internals. | A4 | Public-feature analysis with comparable OSS approaches and stated evidence limits | `PASS` |
| E04 | Establish a traceable capability/requirements matrix, prioritize useful minimum tooling, document buy/reuse/build choices and defer unnecessary capability. | A5 | Capability matrix mapping requirements to reuse/build/defer decisions with rationale | `PASS` |
| E05 | Discover search competitors; extract public page content and terms/headings/entities; support keyword/content gaps, search intent, topic clustering and page mapping. Distinguish content terms from measured rankings and search-demand data. | A7 | Executable capability plus fixtures or recorded runs showing term extraction separated from ranking/demand data | `PASS` |
| E06 | Support evidence-based website audits covering rendering/crawlability/indexability, status codes, redirects, canonicals, sitemaps, robots, metadata, semantic HTML, links, duplication, structured data, mobile/accessibility and performance including LCP, INP, CLS. | A7 | Audit tool output with provenance, missing-metric handling, and tests or recorded runs | `PASS` |
| E07 | Support content planning/briefs, original content quality checks, internal link recommendations, content decay and opportunities when data supports them. | A7 | Planning/quality outputs that cite supporting data and mark unsupported recommendations as unavailable | `PASS` |
| E08 | Support search performance/rank tracking, backlinks, brand mentions and local SEO where reliable data is available; evaluate Search Console and analytics integration, lead attribution and repeatable reports. Paid sources optional with approval. | A7 | Reports or adapters that use available data, mark missing sources, and record any paid-source approval | `PASS` |
| E09 | Support repeatable GEO/AEO evaluation using representative customer prompts, citation/mention tracking, factual accuracy and provider variation. Separate estimates from observations. | A7 | Repeatable prompt-evaluation artifacts that label estimates separately from observations | `PASS` |
| E10 | Deliver executable modular tools, reusable skills, documentation, tested adapters and configuration. Prefer free data sources, allow provider replacement, use mock/fixture tests when live access is unavailable. Expose CLI/API/MCP only where justified. | A7 for tools and tests; A9 for portable usage documentation | Runnable tools, fixture tests, configuration notes, and documented invocation; interface choices justified | `PASS` |
| E11 | Establish baseline, benchmarks, test results, independent review, known limitations, regression checks and a feedback cycle. No result claims without evidence. | A8 | Benchmark and review artifacts containing actual results, limitations and regression notes | `PASS` |
| E12 | Maintain bounded execution phases, concise task packets, persistent artifacts, traceability, verified handoffs, decision logs and human approval boundaries. Use Cursor's own harness, not a newly implemented generic agent framework. | A1 for the orchestration protocol; maintained through A9 | A1 protocol plus later phase packets, artifacts, status records and approval notes; no custom generic runtime | `PASS` |

A0 created the repository foundation. A1 added the orchestration protocol. A2–A4 recorded research. A5 froze scope. A6 selected architecture. A7–A8 implemented and evaluated the fixture MVP. A9 packaged usage docs and the Gudswap handoff. Phase B remains unauthorized.

## Gudswap requirements (Phase B, downstream)

These requirements belong to the separate Gudswap workspace. They are traced here so engine scope stays distinct from project delivery.

| ID | Requirement summary | Intended phase | Acceptance evidence | Status |
|---|---|---|---|---|
| G01 | Understand business, customer journey, actual operations, constraints and qualified-lead objectives; establish confirmed brand facts and baseline. | B0 | Fact baseline that marks unverified claims, including Instagram, as unverified | `NOT_STARTED` |
| G02 | Benchmark EcoFlyp and discover actual organic competitors; analyze content, measured ranking queries, geography, URL and linking structures, gaps and opportunities. Evaluate Goonj, Saahas, EcoDhaga and other relevant businesses independently. | B1 | Competitor research with measured vs extracted distinctions and independent evaluations | `NOT_STARTED` |
| G03 | Audit existing Gudswap codebase and deployed site; preserve working SEO, business behavior and UI; implement justified technical, content-discovery and measurement changes. | B2 for audit; B3 for justified changes | Audit evidence, then reviewed code changes and tests that preserve existing behavior | `NOT_STARTED` |
| G04 | Prioritize Bengaluru local SEO; assess English/Kannada demand, legitimate service area pages, accurate listings, consistent business details, local partnerships and reviews. No doorway pages, fabricated addresses or fake reviews. | B4 | Local SEO strategy with demand evidence, listing accuracy checks and prohibited-tactic exclusions | `NOT_STARTED` |
| G05 | Produce a prioritized 90-day editorial calendar and at least five complete publication-ready original articles, with intent, gaps, evidence, metadata, links, CTA and platform choice. Validate business and environmental claims. | B5 | Calendar plus at least five complete drafts with claim validation notes | `NOT_STARTED` |
| G06 | Evaluate free/low-cost distribution channels, platform-specific drafts and local partnerships. Gudswap's site remains the primary home for original content. No mass duplication or spam. | B6 | Channel evaluation and platform-specific drafts that keep original content on the Gudswap site | `NOT_STARTED` |
| G07 | Audit existing account presence and evaluate additional accounts. Prioritize by audience/effort, referral and brand awareness; assess community rules. Provide setup recommendations and drafts; manual approval for creation or publication. | B6 | Account audit, prioritized recommendations, drafts, and explicit approval boundary for live actions | `NOT_STARTED` |
| G08 | Improve GEO/AEO visibility via accurate entity/service descriptions, crawl accessibility, helpful direct answers, original evidence, legitimate citations and repeatable multi-provider prompt benchmarks. Experimental methods only with evidence. No citation guarantees. | B7 | GEO/AEO changes and benchmark results that separate observations from estimates | `NOT_STARTED` |
| G09 | Use evidence to discover at least one original valuable opportunity beyond the brief; implement only when validated and feasible, otherwise make a concrete proposal. | B9 | Evidence-backed opportunity with either a validated implementation or a concrete proposal | `NOT_STARTED` |
| G10 | Provide actual code changes, tested results, article drafts, distribution/social proposals, competitor intelligence, actionable manual tasks, and 7/30/60/90-day post-deployment measurements. Distinguish local tests from search outcomes requiring indexing and time. | B10 | Final verification pack with local-test vs later-search-outcome distinction and measurement plan | `NOT_STARTED` |
| N01 | Design only: evaluate authorized regional availability and latency monitoring. Explain DNS/TLS/HTTP vs ICMP, alternatives, cost, allowlist, authentication, request limits, logging and synthetic analytics exclusion. No VPN install, proxy activation, real network testing or manufactured traffic. Assess whether this is worthwhile at all. | B8 | Design proposal covering the required checks and a worth/not-worth assessment; no installation or live tests | `NOT_STARTED` |

## Coverage check

Required IDs: `E01` `E02` `E03` `E04` `E05` `E06` `E07` `E08` `E09` `E10` `E11` `E12` `G01` `G02` `G03` `G04` `G05` `G06` `G07` `G08` `G09` `G10` `N01`.

Count: 12 engine + 10 Gudswap + 1 network = 23.
