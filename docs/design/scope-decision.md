# A5 — Scope decision

- **Task:** A5-T01
- **Phase:** A5
- **Goal IDs:** E04, E05–E12; G01–G10 and N01 preserved as deferred
- **Synthesis date:** 2026-12-19
- **Role:** seo-implementation-worker
- **Inputs:** `GOALS.md`; `docs/design/capability-matrix.md`; `docs/design/selected-tools.md`; A2–A4 research artifacts named in the packet
- **Decision status:** Proposed freeze for independent review. Not a governance-file edit. `docs/REQUIREMENTS.md`, `docs/STATUS.md`, `docs/DECISIONS.md`, and `docs/workflow/STATE.yaml` are unchanged.

This decision freezes feasible engine scope. It does not lock architecture, implement tools, authorize Phase B, or purchase data.

---

## Decision

Build a no-paid, fixture-first engine MVP that can audit an allowed own site, extract public competitor pages, produce a provenance-separated keyword/topic gap, emit a content opportunity report, and rerun those checks. Add ranking, backlink, local, and GEO only as evidence and access support. Defer paid indexes, SERP discovery, map-pack monitoring, automated multi-provider GEO collection, content decay, and lead attribution until credentials, approval, or a policy-safe method exist.

Gudswap remains the first later consumer. The engine stays portable. Phase B IDs stay in the contract and stay unimplemented in this repository.

---

## MVP (in scope for later A7, after A6)

The minimum end-to-end workflow is five slices, in this order:

1. **Own-site baseline audit** — rendering/crawlability/indexability evidence the free tools can actually collect: status codes, redirects, canonicals, sitemaps, robots, metadata, semantic HTML, links, duplication, structured-data extraction, mobile capture, accessibility, and lab LCP/INP/CLS. Missing field CWV, hosted schema validation, and URL Inspection stay labeled unavailable.
2. **Competitor public content extraction** — fetch operator-named public URLs, extract main text, headings, metadata, links, and terms. Record URL, retrieval date, robots/fetch status, and tool identity. Extracted terms are page terms.
3. **Keyword/topic gap with provenance** — compare own-site terms, competitor terms, and operator seed hypotheses. Keep optional GSC rows and provider volumes in separate columns when those sources exist. Do not invent demand.
4. **Content opportunity report** — prioritized opportunities and briefs that cite the audit and gap evidence, include a people-first quality checklist, map topics to existing URLs, and suggest human-reviewed internal links. Unsupported recommendations stay unavailable.
5. **Repeatable validation** — fixture reruns, missing-metric handling, recorded commands, and limitation notes. Live smoke only when a later packet allows a request budget.

### Evidence and access support (in MVP, not full collectors)

| Area | In MVP | Not in MVP |
|---|---|---|
| Ranking | Access register. Optional authorized GSC export adapter. Fixture GSC-shaped rows for demo. | Google SERP scrape, SerpBear, paid rank APIs, invented positions |
| Backlinks | Access register. Optional authorized GSC links report. Manual earnable-link notes. | Third-party backlink index, paid-link outreach automation |
| Local | Own-site local-page audit. Manual listing checklist from official GBP help. | Map-pack grids, BrightLocal dependency, fake reviews, doorway pages |
| GEO | Own-site crawlability and facts-in-text checks. Manual dated prompt log. Estimate vs observation labels. | Multi-provider collector, citability scores as results, llms.txt as a requirement |

### Why this MVP

Gudswap later needs a technical baseline, competitor page evidence, honest gaps, and a content opportunity list more than a rank tracker or GEO dashboard. Portable engine value is the same workflow on any allowed site. A2–A4 showed that ranks, volumes, backlink indexes, map-pack monitoring, and multi-provider citation logs are not available on a free, policy-safe path. Adding those collectors would inflate feature count without closing the evidence gap.

---

## Out of scope for the engine MVP

- Architecture, language, runtime, storage, or interface lock (A6)
- Implementing tools in A5
- Gudswap code, content publication, listing edits, or deployment (Phase B)
- Paid API calls or purchases
- Permissionless Google SERP or Maps scraping
- Full E08 rank tracking, backlink indexes, local-pack monitoring, analytics attribution
- Full E09 automated multi-provider citation tracking
- Content decay queues without first-party rows
- Automated article generation and CMS publish
- MCP/API surfaces unless A6 later justifies them
- Generic agent runtime, dashboards, microservices
- N01 network monitoring design (Phase B, design only)
- Firecrawl, SerpBear, SEOVerse, BERTopic, geo-seo-claude, UpgradeSEO platform, OctopusOn stub
- Copying commercial content scores, AI Visibility formulas, or undocumented vendor internals

---

## Expected output contracts

Contracts are field obligations, not a language schema. A6 may choose the serialization.

### Shared envelope

Every MVP artifact includes:

- `target` or URL list
- collection timestamp
- tool or fixture identity and version when a tool ran
- data-class labels from the capability matrix
- coverage notes
- confidence or evidence tag
- unavailable fields listed, not zero-filled
- limitations

### 1. Baseline audit report

Required fields: crawled URLs; status and redirect chains; canonical; robots and sitemap findings; title/description/heading issues; internal/external link issues; duplication hashes or equivalent; extracted structured data; lab LCP/INP/CLS when Lighthouse ran; accessibility findings when collected; rendered-vs-raw note; missing metrics (`field_cwv`, `schema_validation`, `url_inspection`, `index_census`).

Must not: treat Lighthouse SEO score as ranking evidence; treat lab CWV as field CWV; treat `site:` as an index census.

### 2. Competitor extraction record

Required fields: source URL; retrieval date; fetch/robots status; title; headings; main text or a stored extract pointer; extracted terms with model name if KeyBERT ran; links. Competitor set source: operator list.

Must not: label terms as rankings or search demand; fetch unnamed SERP URLs from Google HTML.

### 3. Keyword/topic gap report

Required columns, kept separate: `extracted_page_term`, `sitemap_topic`, `operator_seed_hypothesis`, `gsc_query_row`, `provider_rank_or_volume`. Gap rows cite which sources produced them. Intent labels, if present, are hypotheses. Clusters, if present, are term clusters.

Must not: merge columns; fill missing volume with zero; present seed queries as verified keywords.

### 4. Content opportunity report

Required fields: opportunity ID; supporting audit issue IDs and gap rows; proposed page or refresh target; intent hypothesis; quality-checklist notes; internal-link suggestions marked human-review; claim-check against an operator fact file when one exists; unavailable evidence listed.

Must not: guarantee rankings or citations; require a magic word count; emit scaled near-duplicate location pages.

### 5. Validation record

Required fields: fixture IDs; commands; actual results; classification (`tested`, `untested`, `mocked`, `post_deployment`, `n/a`); missing-metric assertions; regression notes.

Must not: claim a live or credentialed check ran unless it did.

### Access register (E08/E09 support)

Required fields: source name; class (`first_party`, `paid`, `hosted`, `manual`); authorization state; last successful collection or `unavailable`; what the MVP did without it.

---

## Fixture-demo vs live-ready

| State | Meaning | MVP rule |
|---|---|---|
| Fixture-demo | Synthetic or sanitized inputs. No live network required. | Required for every MVP slice before any live claim. |
| Live-ready, no credentials | Same contracts against allowed public URLs, robots respected, bounded budget. | Allowed only when a later packet authorizes the fetches. Not claimed in A5. |
| Live-ready, credentialed | GSC, GA4, GBP, Bing, CrUX key. | Optional. Approval required. Absence does not fail the no-paid MVP. |
| Not live-ready | Paid indexes, SERP discovery, map-pack, automated GEO collection | Remain deferred. |

A5 itself ran no fixture or live SEO check. Those states are design distinctions for A7/A8.

---

## No-paid default

Default execution needs no paid account:

- Public fetches of allowed own-site and operator-named competitor URLs
- Local shortlisted tools
- Operator seed list labeled hypothesis
- Missing GSC, volume, rank, backlink, field CWV, and GEO collector data marked unavailable

Credentials and paid needs are listed in `docs/design/capability-matrix.md`. They are not essential to freeze this scope. This packet did not ask for them, did not log in, and did not purchase anything.

If a later phase finds a credential essential for a specific live measurement, that phase must request approval and keep the no-paid fixture path working.

---

## Cost and licensing limitations

- Default software licenses are the A2 shortlist licenses. Runtime cost is local compute and allowed public fetches.
- First model download for embeddings contacts a model host. Cache and pin revisions.
- OpenSEO/DataForSEO and commercial suites are paid optional paths. A2/A4 prices are vendor claims.
- Firecrawl remains deferred partly for AGPL core and unreviewed Local-only sufficiency.
- BrightLocal public country list did not include India on 2026-12-19.
- No tool is production-ready on current evidence.

---

## GOALS preservation

All 23 GOALS IDs remain in force. G and N items are deferred to Phase B.

| ID | Decision |
|---|---|
| E01 | Reuse A2 OSS evaluation and shortlist. |
| E02 | Reuse A3 community findings as evidence constraints. |
| E03 | Reuse A4 commercial public-feature matrix. No purchase. |
| E04 | This scope freeze and capability matrix. |
| E05 | MVP: competitor public content extraction and keyword/topic gap with provenance. SERP competitor discovery deferred. |
| E06 | MVP: own-site baseline audit. Field CWV and full schema validation deferred. |
| E07 | MVP: content opportunity report. Decay deferred until first-party rows exist. |
| E08 | Evidence and access support in MVP. Rank, backlink, and local collectors deferred. |
| E09 | Evidence and access support in MVP. Automated multi-provider collector deferred. |
| E10 | A7 tools and fixture tests; A9 docs. CLI first. MCP only if A6 justifies it. |
| E11 | Measurement plan in `docs/design/acceptance-measurement-plan.md`; benchmarks in A8. |
| E12 | Cursor harness through A9. No generic runtime. |
| G01 | Deferred to Phase B (B0). Gudswap facts unverified. |
| G02 | Deferred to Phase B (B1). Consumes E05 extraction and gap reports later. |
| G03 | Deferred to Phase B (B2/B3). No Gudswap code or deploy from this repository in Phase A. |
| G04 | Deferred to Phase B (B4). Local evidence/access support only in the engine MVP. |
| G05 | Deferred to Phase B (B5). Consumes E07 opportunity report later. Seed queries remain hypotheses. |
| G06 | Deferred to Phase B (B6). |
| G07 | Deferred to Phase B (B6). Manual approval for account creation or publication. |
| G08 | Deferred to Phase B (B7). Consumes E09 logs and own-site checks later. |
| G09 | Deferred to Phase B (B9). |
| G10 | Deferred to Phase B (B10). Distinguish local tests from search outcomes. |
| N01 | Deferred to Phase B (B8). Design only. No VPN, proxy, live network test, or manufactured traffic. |

No ID is deleted. Scope changes still require explicit review.

---

## Approval boundaries

Still requiring explicit approval:

- Paid APIs
- Live account access (GSC, GA4, GBP, Bing, Ads)
- External publication
- Account creation
- Production deployment
- Manual network setup
- Gudswap changes (Phase B only)

A5 grants none of those approvals.

---

## Handoff to A6

A6 may select architecture and interfaces against this freeze. A6 must not add deferred collectors to the MVP without a scope review. A6 must keep provider adapters replaceable and the no-paid fixture path intact.

Independent review of this packet is the A5 gate. Worker completion is not that gate.

---

## Limitations

- Decisions rest on A2–A4 records dated 2026-12-19. Sources were not re-fetched.
- No runtime evidence was added.
- Effort and Gudswap-relevance ranks are hypotheses.
- This file does not update requirements status values.
