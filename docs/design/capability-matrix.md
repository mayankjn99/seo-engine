# A5 — Capability and requirements matrix

- **Task:** A5-T01
- **Phase:** A5
- **Goal IDs:** E04, E05–E12; every GOALS ID preserved
- **Synthesis date:** 2026-12-19
- **Role:** seo-implementation-worker
- **Inputs:** `GOALS.md`; `docs/REQUIREMENTS.md`; `research/opensource/shortlist.yaml`; `research/opensource/evaluation.md` shortlist and remaining-gap sections; `research/community/findings.md` prioritized techniques, rejected tactics, and missing evidence; `research/commercial/capability-matrix.md` vendor coverage, OSS mapping, and limitations
- **Method:** Merge accepted A2–A4 findings into reuse/adapter/custom/manual/external-provider/defer decisions. Rank by Gudswap relevance and portable engine value. Do not optimize for feature count. This file does not lock language, runtime, storage, or interfaces. A6 owns architecture. No tool was implemented, cloned, installed, or runtime-tested in this packet.

Claim tags used below: `verified_source_observation` for facts recorded in the named research artifacts; `hypothesis` for integration, effort, and value judgments; `unavailable` for metrics or data that A2–A4 could not obtain. Missing numeric fields stay unknown, not zero.

This matrix is the A5 buy/reuse/build record. It is not an implementation, not a Gudswap audit, and not a ranking or citation forecast.

---

## Task contract

**Objective.** Freeze a feasible engine scope: every E ID mapped to a specific decision, MVP defined, deferred items preserved, no-paid default designed.

**Allowed inputs.** Packet A5-T01; A5 prompt; coding guidelines; the research artifacts named above.

**Expected outputs.** This file; `docs/design/selected-tools.md`; `docs/design/scope-decision.md`; `docs/design/acceptance-measurement-plan.md`; `docs/design/A5-T01.result.yaml`.

**Non-goals.** Architecture or stack lock; implementing tools; editing `STATE.yaml`, `STATUS.md`, `REQUIREMENTS.md`, or `DECISIONS.md`; paid APIs; Gudswap changes.

**Acceptance.** Every E ID has a specific decision; MVP, out-of-scope items, output contracts, and cost/licensing limits are explicit; every GOALS ID is preserved including deferred G and N items; no-paid default is designed; fixture-demo vs live-ready is distinguished; no engine architecture lock.

---

## Decision vocabulary

| Decision | Meaning in this matrix |
|---|---|
| `reuse` | Use an accepted research artifact or an existing Cursor harness capability as-is. |
| `adapter` | Wrap a shortlisted OSS tool or a first-party export behind a thin, replaceable boundary. |
| `custom` | Write a small engine-owned report, contract, or check that no shortlisted tool supplies. |
| `manual` | Human-operated step with a recorded checklist. No automated collector. |
| `external provider` | First-party account, hosted validator, or paid dataset. Credentials or approval required. Not a default. |
| `defer` | Keep the requirement ID. Do not build the capability in the A7 MVP. |

A row may list a primary decision and a supporting decision. The primary decision is the A7 default path.

---

## Ranking rules

Priority is Gudswap relevance as the first later consumer, plus portable engine value for any later site. Feature count is not a ranking input.

| Rank | Capability slice | Why this rank | MVP? |
|---|---|---|---|
| R1 | Own-site baseline audit | G03 later needs crawl, index, metadata, links, structured-data extraction, lab CWV, and accessibility evidence. Portable to any site. Free OSS path exists. | Yes |
| R2 | Competitor public content extraction | G02 later needs public page terms, headings, and entities. Portable. Operator-supplied URLs close the free SERP-discovery gap without scraping Google. | Yes |
| R3 | Keyword/topic gap with provenance | G02/G05 later need gaps that keep extracted terms, seed hypotheses, GSC rows, and vendor volumes in separate columns. Portable. | Yes |
| R4 | Content opportunity report | G05 later needs briefs and quality checks that cite evidence and mark unsupported claims unavailable. Portable. | Yes |
| R5 | Repeatable validation | E11/E12 require fixtures, missing-metric handling, and independent review. Portable. | Yes |
| R6 | Ranking evidence and access | E08. First-party Search Console when authorized. No permissionless Google SERP scrape. Paid rank APIs optional. | Evidence/access only |
| R7 | Backlink evidence and access | E08. First-party links report when authorized. No free third-party index. Paid indexes optional. | Evidence/access only |
| R8 | Local evidence and access | E08/G04. Own-site local-page checks and a manual listing checklist. No map-pack scrape. BrightLocal India coverage unlisted. | Evidence/access only |
| R9 | GEO evidence and access | E09/G08. Own-site facts-in-text and crawlability. Manual dated prompt logs. Multi-provider collector deferred. | Evidence/access only |
| R10 | Content decay, lead attribution, automated GEO collection, paid rank/volume/backlink indexes | Useful later. Blocked by credentials, paid data, or missing free methods. | Defer from MVP |

Gudswap seed queries remain hypotheses. A3 recorded volumes, rankings, and Kannada demand as unavailable.

---

## E-ID decision summary

Every engine requirement has one primary decision. Supporting decisions are listed where the requirement splits.

| ID | Primary decision | Supporting decisions | A7 default | Confidence | Effort | Status of the requirement itself |
|---|---|---|---|---|---|---|
| E01 | `reuse` | none | Reuse A2 shortlist and evaluation. No new clone unless a later packet justifies isolated inspection. | High as research record. Runtime of shortlisted tools remains untested. | None in A5. A7 pins revisions after A6. | Research `PASS` in `docs/REQUIREMENTS.md`. |
| E02 | `reuse` | none | Reuse A3 findings as evidence constraints. | High as dated source record. Community consensus unavailable. | None in A5. | Research `PASS`. |
| E03 | `reuse` | none | Reuse A4 commercial matrix as a requirements reference. Do not copy proprietary scores or internals. | High as public-page record. Products unrun. | None in A5. | Research `PASS`. |
| E04 | `custom` | `reuse` of A2–A4 | This matrix, selected-tool inventory, scope decision, and measurement plan. | High that the mapping is traceable to named artifacts. Low that any tool has been run. | A5 documentation only. | This packet. Worker claim only. |
| E05 | `adapter` | `custom` gap/provenance; `manual` competitor URL list; `defer` SERP competitor discovery; `external provider` optional paid ranks | Extract public pages and terms. Compare own site to named competitors. Label every term by source. | Medium. Extraction libraries are shortlisted; runtime untested. Free Google competitor discovery unavailable. | Medium. | `NOT_STARTED` implementation. |
| E06 | `adapter` | `custom` provenance wrapper; `external provider` field CWV/CrUX and hosted schema validators later | HTML audit, rendered capture, lab LCP/INP/CLS, structured-data extraction, missing-metric labels. | Medium. Tools shortlisted; runtime untested. Field CWV and full schema validation remain gaps. | Medium. | `NOT_STARTED`. |
| E07 | `custom` | `adapter` checklists from claude-seo and ZensInk; `defer` decay until first-party rows exist | Opportunity report and briefs from extracted evidence. Human-reviewed internal-link suggestions. | Medium for checklist briefs. Low for automated quality scores. Runtime untested. | Medium. | `NOT_STARTED`. |
| E08 | `defer` | `manual` listing checklist; `adapter` GSC/GA4 when authorized; `external provider` paid ranks/backlinks optional | Evidence and access support only: record whether GSC, analytics, GBP, and paid indexes are available. Do not invent ranks, volumes, or backlinks. | High that free third-party rank, volume, and backlink data were unavailable in A2/A3. | Low for the access record. High if paid collectors are later approved. | `NOT_STARTED`. Full rank/backlink/local monitoring deferred. |
| E09 | `manual` | `custom` estimate-vs-observation labels; `defer` multi-provider collector; `external provider` paid GEO products optional | Dated representative prompt log. Own-site crawlability and facts-in-text checks. Separate estimates from observations. | High that no free multi-provider collector was shortlisted. Low that a one-day check is a GEO result. | Low for the manual log. High for automation. | `NOT_STARTED`. Automated citation tracking deferred. |
| E10 | `custom` | `adapter` shortlisted CLIs/libraries; CLI justified; MCP only if A6 later justifies | Modular tools, fixture tests, secret-free example config, documented invocation. Prefer free sources. | Medium. Interfaces exist on shortlisted tools; no production adapter exists. | High in A7. None in A5. | `NOT_STARTED`. |
| E11 | `custom` | `reuse` independent review protocol | Baseline, fixture benchmarks, recorded commands, limitations, regression notes. No result claims without evidence. | High as a process requirement. Measurement of live SEO outcomes remains later and time-dependent. | Medium in A8. Plan only in A5. | `NOT_STARTED`. |
| E12 | `reuse` | none | Cursor harness, packets, artifacts, review gates, human approval boundaries. No generic agent runtime. | High. A1 protocol already `PASS`. | Ongoing through A9. | `IN_PROGRESS` through A9. |

---

## Capability rows

Each row is a capability slice, not a vendor feature. Source prerequisites name the research artifact or data class. Expected user value is a later operator outcome, not a ranking claim. Confidence is about whether the decision is justified by A2–A4 evidence, not about untested runtime quality.

### E01–E04 research and scope

| Slice | Decision | Source / data prerequisites | Expected user value | Confidence | Effort | Risks |
|---|---|---|---|---|---|---|
| E01 OSS evaluation record | `reuse` | `research/opensource/evaluation.md`; `research/opensource/shortlist.yaml`; retrieval 2026-12-19 | Later implementers can pin licenses, SHAs, and adaptation constraints without repeating A2. | High as research. Runtime untested (`runtime_tested: false`). | None | Treating A2 source inspection as proof the tools run. |
| E02 community evidence record | `reuse` | `research/community/findings.md`; retrieval 2026-12-19 | Audit and content work follow official crawl, content, spam, local, and AI-search constraints. | High as dated record. Consensus unavailable. | None | Treating vendor or community anecdotes as ranking proof. |
| E03 commercial public-feature record | `reuse` | `research/commercial/capability-matrix.md`; retrieval 2026-12-19 | Engine scope can name comparable public workflows without buying or copying products. | High as public-page record. Internals unknown. | None | Copying proprietary scores, crawl internals, or undocumented claims. |
| E04 capability matrix and scope freeze | `custom` | This A5 packet and the three research files above | A6 can design architecture against a frozen MVP instead of an unbounded feature list. | High that every E ID is mapped. Low that runtime will match the mapping. | A5 docs | Silent scope expansion; architecture lock before A6. |

### E05 competitor extraction, terms, gaps, clustering, page mapping

| Slice | Decision | Source / data prerequisites | Expected user value | Confidence | Effort | Risks |
|---|---|---|---|---|---|---|
| Discover search competitors from Google SERPs | `defer` | Free policy-safe Google ranking data unavailable (A2 remaining gap; A3 E15). Paid OpenSEO/DataForSEO optional with approval. | Automated competitor discovery from live SERPs. | High that the free path cannot do this. | High if later approved | Permissionless Google SERP scraping is rejected. |
| Operator-supplied competitor URL list | `manual` | Named public URLs. For Gudswap later: EcoFlyp and independently evaluated businesses, after Phase B authorization. | A lawful URL list the extractor can fetch. | High as a process. | Low | Treating a seed list as measured organic competitors. |
| Fetch public competitor and own-site pages | `adapter` | Crawl4AI and/or Trafilatura and/or Playwright. Robots on. No stealth. Bounded crawl. Public pages only. | Repeatable HTML/Markdown capture with URL, date, and fetch status. | Medium. Shortlisted; untested. | Medium | Ignoring robots; stealth modes; crawling search engines; unbounded request budgets. |
| Extract main text, headings, metadata, links | `adapter` | Trafilatura on fetched HTML. Playwright or Crawl4AI when JS rendering is required. | Page content the gap step can compare. | Medium. | Medium | Labeling extracted terms as rankings or demand. |
| Extract terms, keyphrases, headings, entities | `adapter` | KeyBERT plus sentence-transformers on cleaned text. Pin a model revision. Disable KeyLLM. | Comparable page-term lists with scores labeled as extraction scores. | Medium. Clustering quality untested. | Medium | Presenting KeyBERT scores as difficulty or rank. First model download contacts a model host. |
| Sitemap topic compare | `adapter` | ZensInk `competitor_gap.py` or equivalent sitemap topic compare after source review. | Topic overlap from public sitemaps, labeled as sitemap topics. | Low-medium. ZensInk runtime untested. | Low-medium | Treating sitemap topics as ranking keywords. |
| Keyword/content gap with provenance | `custom` | Own-site terms, competitor terms, operator seed list, optional later GSC rows. Four source columns required. | A gap report a writer can use without confusing content terms with demand. | High that the provenance split is required by E05 and coding guidelines. | Medium | Mixing columns; inventing volume or difficulty. |
| Search intent labels | `custom` | Extracted headings/text plus operator review. No paid intent API. | Hypothesis intent labels on seed or extracted phrases. | Low. Intent classifiers were not evaluated. | Low | Presenting guessed intent as measured query intent. |
| Topic clustering of a supplied list | `adapter` | KeyBERT + sentence-transformers. BERTopic deferred. | Term groups on an operator-reviewed list. Not SERP clusters. | Medium that term grouping is enough for the first E05 slice. Quality untested. | Low-medium | Presenting term clusters as SERP clusters or search demand. A4 recorded Snezzi’s public tool page making the same distinction. |
| Page mapping | `custom` | Own-site URL inventory from the audit crawl plus extracted topics. | Which existing URL covers which topic, and which topics have no page. | Medium. | Low-medium | Mapping to pages that were not fetched. |
| Ranked competitor keywords, volume, difficulty | `external provider` | Paid provider or later approved adapter. GSC for own-site queries when authorized. | Measured or provider-labeled demand and ranks. | High that this is not free. | High + cost | Treating vendor KD as a Google metric. |

### E06 website audit

| Slice | Decision | Source / data prerequisites | Expected user value | Confidence | Effort | Risks |
|---|---|---|---|---|---|---|
| HTML crawl, status, redirects, canonicals, robots, sitemaps, metadata, headings, links, duplication | `adapter` | SEOnaut for HTML audit. claude-seo `sitemap_discovery.py` and ZensInk sitemap parse as script/checklist reuse after review. Target site must allow the crawl. | Issue list with URL, issue ID, and crawl timestamp. | Medium. SEOnaut has no JS renderer, no JSON-LD reporter, no LCP/INP/CLS. | Medium | Treating TTFB as LCP. Default SEOnaut Compose passwords if the app is ever run. |
| JS-rendered HTML and mobile capture | `adapter` | Playwright or Crawl4AI. Bound navigation. No credentials in artifacts. | Rendered DOM for pages that HTML crawlers miss. | Medium. | Medium | Unbounded browser crawls; storing cookies. |
| Lab LCP, INP, CLS, basic SEO, accessibility | `adapter` | Lighthouse + Lighthouse CI collect/assert. Local Chrome. Store JSON with URL, timestamp, version, form factor. | Lab performance and a11y evidence. | Medium. Lab metrics are not field CWV. | Medium | Treating Lighthouse SEO score as ranking evidence. Temporary public LHCI upload. |
| Structured-data extraction | `adapter` | extruct on already-fetched HTML. claude-seo `parse_html.py` as optional JSON-LD parse reuse. | Extracted JSON-LD, Microdata, Open Graph, and related syntaxes, labeled as extraction. | Medium. extruct does not validate schema.org or Google rich results. | Low-medium | Treating extraction as validation. |
| General schema.org / Google rich-result validation | `defer` | Hosted validators in GOALS (`validator.schema.org`, Rich Results Test) are research inputs, not OSS dependencies. | Pass/fail against published validators. | High that A2 left this incomplete. | Medium later | Claiming rich-result eligibility from extraction alone. |
| Field CWV / CrUX | `external provider` | CrUX or PageSpeed Insights. May need an API key for quota. Not required for MVP lab audit. | Field LCP/INP/CLS when available. | High that Lighthouse lab is not field data. | Low-medium later | Reporting lab numbers as field CWV. Unknown stays unknown. |
| `site:` as index census | `defer` | A3 E07: `site:` is a hint, not a census. URL Inspection needs a verified property. | None in MVP. | High as official limitation. | None | Counting indexed URLs from `site:`. |
| Crawl-budget program | `defer` | A3 E08: apply only to large or rapidly changing sites. | None for a small-site MVP. | High as official scope. | None | Over-scoping a small site. |

### E07 content planning, quality, links, decay, opportunities

| Slice | Decision | Source / data prerequisites | Expected user value | Confidence | Effort | Risks |
|---|---|---|---|---|---|---|
| Content opportunity report and briefs | `custom` | Gap report, audit issues, operator seed hypotheses, optional GSC rows. Checklist ideas from claude-seo and ZensInk after review. Do not adopt Claude-only orchestration. | Prioritized opportunities with cited evidence, intent hypothesis, and unavailable fields marked. | Medium. Brief runtime quality untested. | Medium | Indiscriminate AI content; treating a content score as citation or ranking likelihood. |
| Original content quality checks | `custom` | Official helpful-content questions from A3 E02. Human review. | A checklist against people-first, current, original pages. | High as official guidance. Ranking effect unmeasured. | Low | Magic word count; scaled unoriginal pages. |
| Internal-link inventory | `adapter` | SEOnaut / crawl link extraction. | Broken and internal link list. | Medium. | Low-medium | Confusing inventory with automated insertion. |
| Internal-link recommendations | `custom` | Link inventory plus topic/page map. Human-reviewed suggestions only. | Suggested in-body targets for a small site. | Medium. | Low | Copying a vendor point rule; automated insertion. |
| Brand / fact policy file | `manual` | Human-approved facts. Phase B owns Gudswap facts. Engine may accept an operator fact file. | Claims in briefs can be checked against confirmed facts. | High as a process. Gudswap facts unverified in Phase A. | Low | Inventing business facts. |
| Content decay | `defer` | Authorized Search Console rows. A2 shortlist has no verified decay monitor. | Refresh queue when pages are old enough and GSC exists. | High that decay without GSC is unavailable. | Medium later | Copying a vendor 90-day rule as an engine requirement. Treating lost AI citations as a one-day GEO result. |
| Automated article generation | `defer` | Not required for the opportunity report. Publication is a Phase B approval boundary. | None in MVP. | High that GOALS forbids indiscriminate AI content. | None | Scaled unoriginal pages. |

### E08 ranking, backlinks, mentions, local, analytics, attribution

E08 in the MVP is evidence and access support only. Full collectors stay deferred.

| Slice | Decision | Source / data prerequisites | Expected user value | Confidence | Effort | Risks |
|---|---|---|---|---|---|---|
| Access and evidence register | `custom` | Operator states which first-party accounts and paid sources are authorized. Missing sources recorded as unavailable. | Reports show what was and was not measurable. | High. | Low | Recording missing ranks as zero. |
| Search Console performance rows | `adapter` | Verified property and credentials. Free Google product after verification. Not available in A3. | Own-site queries, clicks, impressions, CTR, pages. | High that GSC is the policy-safe Google performance source (A3 E15). | Medium when authorized | Logging in without approval. Mixing GSC rows with extracted terms. |
| Rank tracking via SERP scrape or proxy | `defer` | SerpBear deferred. Google HTML scraping conflicts with project crawl boundary. | None in MVP. | High. | None | Terms risk; fabricated ranks. |
| Paid rank / volume / SERP competitor rows | `external provider` | OpenSEO/DataForSEO or another approved paid API. Not purchased. | Provider-labeled ranks and volumes. | High that this is paid. Vendor prices are `vendor_claim`. | High + cost | Using paid data without approval; treating vendor metrics as Google metrics. |
| Third-party backlink index | `external provider` | Paid index. No free third-party index verified in A2/A3. | Competitor link profiles. | High that the free path cannot recreate the index. | High + cost | Scraping vendor UIs; buying ranking links. |
| First-party links report | `adapter` | Search Console links after authorization. | Own-site linking domains Google reports. | Medium. Report not opened in A3. | Low-medium later | Treating GSC links as a complete web index. |
| Earnable-link prospect list | `manual` | Public pages and operator research. Spam-policy constraint: earn editorial links; qualify paid links. | A human outreach list. No automated paid placement. | Medium as a planning aid. | Low | Paid ranking links, link exchanges, buying a placement because an assistant cites the page. |
| Brand mentions | `manual` | Operator-collected public mentions. No free mention index shortlisted. | Dated mention notes. | Low. | Low | Inauthentic mentions. |
| Local listing / map-pack monitoring | `defer` | A2 remaining gap. Do not scrape Google Maps. BrightLocal platform countries listed USA, UK, Canada, Australia; India unlisted on 2026-12-19. | Automated local-rank grids. | High that runtime monitoring is unavailable. | High later | Map scraping; paid local rank; fake reviews. |
| Manual local listing checklist | `manual` | Public GBP help: real-world name, eligible address or service area, categories, genuine reviews. Live GBP login not performed in A3. | A later Phase B accuracy checklist. | High as official help text. Live listing state unavailable. | Low | Fabricated addresses; keyword-stuffed names; doorway pages. |
| Own-site local landing-page checks | `adapter` | Same E06 audit stack on service/location pages. | Crawl, metadata, and duplication issues on local pages. | Medium. | Low | Flagging legitimate distinct local pages as doorways without evidence, or missing near-duplicate city pages. |
| Analytics and lead attribution | `defer` | GA4 / form exports after authorization. GOALS: do not claim every WhatsApp click is a lead. | First-touch or labeled match reports. | High that no OSS crawler substitutes for analytics. | Medium later | Inventing a closed-loop learning system. |
| Repeatable E08 reports | `custom` | Whatever sources the access register marks available. | A report that can be rerun and compared. | High as a contract. | Low-medium | Filling missing metrics with zeros. |

### E09 GEO / AEO evaluation

E09 in the MVP is evidence and access support only.

| Slice | Decision | Source / data prerequisites | Expected user value | Confidence | Effort | Risks |
|---|---|---|---|---|---|---|
| Representative prompt list | `manual` | Operator-supplied customer questions. Gudswap prompts wait for Phase B facts. | A short, dated prompt set. | High as a process. | Low | Treating seed queries as verified demand. |
| Dated prompt observation log | `manual` | Human or later approved collector. Record provider, date, prompt, mention, citation, and factual notes. Repeat over days. | Observations separated from estimates. | High that a one-day check is not a GEO result (A3). | Low | One-day citation checks; merging Google, Bing, and ChatGPT metrics. |
| Multi-provider automated citation collector | `defer` | A2 remaining gap. No shortlisted free collector. Paid Otterly/Peec/Snezzi/Profound optional later with approval. | Daily multi-engine mention tracking. | High that this is not free. | High + cost | UI scraping; personalization; treating AI Visibility scores as Google metrics. |
| Factual accuracy against a fact list | `custom` | Operator fact file. Phase B confirms Gudswap facts. | Flag answers that contradict confirmed facts. | Medium. Fact-check internals of commercial tools were not observed. | Low-medium | Inventing facts; treating a vendor fact-check as measured accuracy. |
| Own-site GEO-supporting checks | `adapter` | E06 crawlability, indexability, facts in visible text, structured-data extraction. Google AI optimization guide: foundational SEO still applies. | Pages that can be crawled and that state important facts in text. | High as official Google guidance. Citation outcomes unmeasured. | Low, reuses E06 | Citation guarantees; treating schema as required for generative features. |
| llms.txt, Markdown alternates, special GEO files | `defer` | A3 E30: not Google Search requirements. Other services experimental. Markdown-for-AI test failed under stated limits. | None in MVP. | High as official Google statement. | None | Treating experimental files as ranking or citation requirements. |
| Citability / GEO scores from skill packs | `defer` | claude-seo GEO claims are estimates. geo-seo-claude deferred. | None as a measured result. | High that scores are estimates until measured. | None | Publishing heuristic scores as observations. |

### E10–E12 delivery, measurement, governance

| Slice | Decision | Source / data prerequisites | Expected user value | Confidence | Effort | Risks |
|---|---|---|---|---|---|---|
| Modular executable tools | `custom` | A6 architecture, then A7 implementation of approved MVP slices only. | Runnable commands with provenance. | Medium. No tools exist yet. | High in A7 | Placeholder implementations described as working. |
| Fixture / mock tests | `custom` | Synthetic or sanitized HTML and recorded snapshots. | Repeatable validation without live access. | High as coding-guideline requirement. | Medium in A7 | Using live crawls as the only test path. |
| CLI interface | `custom` | Justified as the smallest operator surface. Exact CLI shape is an A6 choice. | Documented invocation. | Medium. | Medium in A7 | Building a UI dashboard without need. |
| MCP / API | `defer` | Expose only where A6 later justifies. Several shortlisted tools already offer MCP; that does not require the engine to. | Optional later agent access. | High that MCP is not required to freeze scope. | Later | Adopting hosted third-party MCP defaults (SEOVerse rejection). |
| Secret-free example config | `custom` | Only if config is actually needed. | Operators can run fixtures without credentials. | High. | Low in A7 | Committing secrets. |
| Provider replacement | `custom` | Paid and first-party sources behind adapters. | Free default remains usable if a provider is absent. | High as coding guideline. | Medium in A7 | Hard-wiring DataForSEO or a commercial suite. |
| Baselines, benchmarks, regression, independent review | `custom` | A8. This A5 plan defines what to measure. | Evidence-backed pass/fail. | High as process. | Medium in A8 | Claiming tests ran when they did not. |
| Bounded phases, packets, artifacts, approvals | `reuse` | A1 protocol. Cursor harness. | Traceable handoff. | High. | Ongoing | Building a generic agent runtime. |
| Portable usage documentation | `defer` | A9. | Later operators can rerun tools. | High that A9 owns this. | A9 | Writing usage docs before tools exist. |

---

## GOALS ID preservation

Every GOALS ID is retained. G and N items are deferred to Phase B in the separate Gudswap workspace. This repository does not implement them in Phase A.

| ID | Preservation | Phase | Engine relationship | Notes |
|---|---|---|---|---|
| E01 | Preserved. `reuse` A2 record. | A2 done | Evidence for tool selection | Runtime still untested. |
| E02 | Preserved. `reuse` A3 record. | A3 done | Policy and evidence constraints | Consensus unavailable. |
| E03 | Preserved. `reuse` A4 record. | A4 done | Public commercial reference | No purchase. |
| E04 | Preserved. This A5 matrix. | A5 | Scope freeze | Architecture not locked. |
| E05 | Preserved. MVP adapter + custom gap. | A7 | Core MVP | SERP discovery deferred. |
| E06 | Preserved. MVP adapter audit. | A7 | Core MVP | Field CWV and full schema validation deferred. |
| E07 | Preserved. MVP opportunity report. | A7 | Core MVP | Decay deferred until GSC. |
| E08 | Preserved. Evidence/access support in MVP; collectors deferred. | A7 support; later collectors | Access register, optional GSC adapter | Paid sources optional with approval. |
| E09 | Preserved. Manual logs and own-site checks in MVP; collector deferred. | A7 support; later collector | Estimate vs observation labels | No citation guarantees. |
| E10 | Preserved. A7 tools and tests; A9 docs. | A7 / A9 | Delivery | CLI first; MCP only if justified. |
| E11 | Preserved. Measurement plan now; benchmarks in A8. | A8 | Validation | No result claims without evidence. |
| E12 | Preserved. Cursor harness through A9. | A1–A9 | Governance | No generic runtime. |
| G01 | Deferred to Phase B. | B0 | Consumes engine baseline later | Gudswap facts unverified. Instagram unverified. |
| G02 | Deferred to Phase B. | B1 | Consumes E05 extraction and gap reports | EcoFlyp, Goonj, Saahas, EcoDhaga evaluated independently later. |
| G03 | Deferred to Phase B. | B2 / B3 | Consumes E06 audit | No Gudswap code or deploy from this repository in Phase A. |
| G04 | Deferred to Phase B. | B4 | Consumes local evidence/access support | No doorway pages, fabricated addresses, or fake reviews. English/Kannada demand unmeasured. |
| G05 | Deferred to Phase B. | B5 | Consumes E07 opportunity report | Seed queries remain hypotheses. |
| G06 | Deferred to Phase B. | B6 | Distribution drafts later | No mass duplication or spam. |
| G07 | Deferred to Phase B. | B6 | Account recommendations later | Manual approval for creation or publication. |
| G08 | Deferred to Phase B. | B7 | Consumes E09 logs and own-site checks | Experimental methods only with evidence. |
| G09 | Deferred to Phase B. | B9 | Opportunity discovery later | Implement only when validated. |
| G10 | Deferred to Phase B. | B10 | Measurement after deployment later | Distinguish local tests from search outcomes. |
| N01 | Deferred to Phase B. Design only. | B8 | Not an engine MVP capability | No VPN install, proxy activation, real network testing, or manufactured traffic. Assess whether monitoring is worthwhile at all. |

Count preserved: 12 engine + 10 Gudswap + 1 network = 23.

---

## Data-class contract

Every later output must keep these classes in separate fields. Mixing them is a failed contract.

| Data class | Meaning | Allowed MVP source | Forbidden presentation |
|---|---|---|---|
| `extracted_page_term` | Term, heading, or entity taken from a fetched page | Trafilatura / KeyBERT / headings | Ranking, volume, or difficulty |
| `sitemap_topic` | Topic inferred from a public sitemap URL or title | Sitemap compare | Ranking keyword |
| `operator_seed_hypothesis` | Human-supplied query or topic, including GOALS seed queries | Operator list | Verified keyword or volume |
| `gsc_query_row` | First-party Search Console row | Authorized GSC export | Third-party rank |
| `provider_rank_or_volume` | Paid or vendor metric | Approved external provider only | Google metric |
| `lab_metric` | Lighthouse lab LCP/INP/CLS | Local Lighthouse | Field CWV |
| `field_metric` | CrUX / field CWV | Authorized CrUX/PSI | Lab substitute when missing |
| `extracted_structured_data` | Syntax extracted from HTML | extruct | Schema.org or rich-result pass |
| `geo_observation` | Dated prompt result for one provider | Manual log or later approved collector | Estimate or citation guarantee |
| `geo_estimate` | Heuristic citability or vendor AI score | Labeled estimate only | Observation |
| `unavailable` | Source not authorized, not fetched, or not applicable | Access register | Zero |

---

## Fixture-demo vs live-ready

| Capability | Fixture-demo | Live-ready without credentials | Live-ready with credentials | Not live-ready without paid or new method |
|---|---|---|---|---|
| Own-site baseline audit | Sanitized HTML, robots, sitemap, and Lighthouse JSON fixtures | Public fetch of an allowed own-site URL, robots respected, bounded budget | URL Inspection / Page indexing after GSC verification | Field CWV if CrUX/PSI quota needs a key and none is approved |
| Competitor public content extraction | Recorded competitor HTML snapshots | Public fetch of operator-named competitor URLs | Same | Automated Google SERP competitor discovery |
| Keyword/topic gap with provenance | Fixture term lists in four source columns | Gap from live extracts plus seed hypotheses | Gap plus GSC rows | Volume, difficulty, ranked competitor keywords |
| Content opportunity report | Fixture gap + audit inputs | Report from live extracts and audit | Report plus GSC | Decay queue; paid content-score products |
| Repeatable validation | Required. Fixture reruns must match contracts | Live smoke only when a later packet allows a request budget | Credentialed checks labeled separately | Paid-provider checks |
| Ranking evidence | Fixture GSC-shaped rows labeled fixture | Access register only | Authorized GSC export | Third-party rank tracking |
| Backlink evidence | Fixture link lists labeled fixture | Access register only | Authorized GSC links report | Third-party backlink index |
| Local evidence | Fixture local-page HTML | Own-site local page audit | GBP login later in Phase B | Map-pack monitoring |
| GEO evidence | Fixture prompt-log rows labeled fixture | Own-site facts-in-text and crawl checks | Search Console generative reports after access | Multi-provider automated citation collection |

Fixture-demo proves the contract. Live-ready means the same contract can run against allowed public URLs. Neither state is claimed until A7/A8 actually run the checks.

---

## No-paid default and credential / paid needs

The default path uses public page fetches of allowed sites, local shortlisted tools, operator-supplied competitor URLs, seed queries labeled as hypotheses, and missing metrics labeled unavailable.

Credentials and paid sources below are listed. None were purchased, logged into, or called in this packet. They are not essential to freeze or demo the MVP.

| Need | Class | Why it may be wanted later | MVP default if absent |
|---|---|---|---|
| Google Search Console | Credential, free after verification | Own-site queries, pages, links, generative reports, URL Inspection | Unavailable. Do not invent rows. |
| GA4 | Credential, free after setup | Lead and referral reporting | Unavailable. |
| Google Business Profile | Credential, free | Listing accuracy | Manual public checklist only; live state unavailable. |
| Bing Webmaster | Credential, free | Optional first-party Bing rows | Unavailable. |
| Google Ads / Keyword Planner | Account | Volume estimates | Unavailable. Seed queries stay hypotheses. |
| CrUX / PageSpeed Insights API | Hosted; key may be needed for quota | Field CWV | Lab Lighthouse only. Field metrics unavailable. |
| schema.org validator / Rich Results Test | Hosted manual | Structured-data validation | Extraction only. Validation deferred. |
| DataForSEO / OpenSEO | Paid | Ranks, volume, SERP competitors, backlinks | Not used. |
| Ahrefs, Semrush, Surfer, Clearscope, BrightLocal, Otterly, Peec, Snezzi, Profound | Paid commercial | Indexes, briefs, local, GEO | Not purchased. Public pages used only as A4 references. |
| Serper or similar SERP APIs | Paid | Rank rows | Not used. |
| KeyLLM / hosted LLM APIs | Paid | Optional extraction backends | Disabled. |
| Model-host download for sentence-transformers | Network, usually free | First local embedding model fetch | Fixture path can stub embeddings. Live term extraction needs the model cache. |

Paid APIs, live account access, and production deployment still require explicit approval.

---

## Cost and licensing limitations

Software licenses on the shortlisted default path are recorded in A2 as MIT, Apache-2.0, or BSD-3-Clause. Those license tags are `verified_source_observation` from A2, not a new legal review in A5.

| Item | Limitation |
|---|---|
| Shortlisted OSS | License-free software. Data cost is separate. Runtime untested. Not production-ready on A2 evidence. |
| OpenSEO | MIT software; DataForSEO pay-as-you-go required for SEO data. Vendor price claims recorded in A2, not re-verified here. Optional adapter only. |
| Firecrawl | Deferred. AGPL-3.0 core. Legal review not done. |
| Commercial suites | Public list prices in A4 are vendor claims. Poor default buy for a small local startup. Not purchased. |
| BrightLocal | Lowest public local-SEO list price in A4; India not listed on the pricing FAQ retrieved 2026-12-19. |
| Model downloads | Local inference after download. Cache models. Pin revisions. |
| SEOnaut | Self-host needs Go and MySQL if the app is run. A6 may wrap issue concepts without adopting the full app. This matrix does not lock that choice. |
| Lighthouse | Local Chrome. Real HTTP to the target. |

---

## Rejected tactics carried into scope

These remain rejected. They are not deferred features.

- Permissionless Google SERP or Maps scraping
- Fabricated rankings, volumes, difficulty, or backlinks
- Vendor DR, KD, Authority Score, or AI visibility scores treated as Google metrics
- Paid ranking links, fake reviews, paid local rank
- Doorway city pages and scaled unoriginal page sets
- llms.txt or special schema as Google Search requirements
- One-day citation checks as GEO results
- SEOVerse and hosted OpenSEO MCP as a default
- Generic agent runtime

---

## Architecture non-lock

This matrix names reuse candidates from A2. It does not select a language, runtime, storage engine, process model, or interface. Shortlisted tools span Python, Node, and Go. A6 chooses the stack after this gate. Naming a library here does not require the engine to adopt that library’s language.

No `tools/`, tests, or package manifests were created.

---

## Limitations

- A2–A4 artifacts were not re-fetched. Retrieval dates remain 2026-12-19 as those files record.
- No shortlisted tool was installed or run. Confidence values are evidence-justified decisions, not runtime measurements.
- Commercial products were not logged into. A4 public-page limits still apply.
- Gudswap operations, Instagram, and seed-query demand remain unverified.
- `docs/REQUIREMENTS.md` was not edited. Traceability for this packet lives in this file and `docs/design/scope-decision.md`.
- Effort bands are hypotheses.

## Checks intended for this packet

Document completeness against E01–E12, G01–G10, N01, decision vocabulary, MVP slices, fixture vs live-ready, and no-paid default. Results are recorded in `docs/design/A5-T01.result.yaml` after the files exist.
