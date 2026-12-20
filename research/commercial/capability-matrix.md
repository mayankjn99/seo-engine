# A4 — Commercial capability matrix

- **Task:** A4-T04
- **Phase:** A4
- **Goal IDs:** E03, E04, E05, E06, E07, E08, E09
- **Retrieval date of cited vendor pages:** 2026-12-19
- **Synthesis date:** 2026-12-19
- **Role:** seo-research-worker
- **Inputs reconciled:** `research/commercial/partials/A4-T01-snezzi.md`, `A4-T01.result.yaml`, `A4-T02-seo-platforms.md`, `A4-T02.result.yaml`, `A4-T03-local-geo.md`, `A4-T03.result.yaml`, `research/opensource/shortlist.yaml`, and `research/community/findings.md` sections 4 (rejected tactics) and 5 (missing evidence) only.
- **Method:** Consolidate the three A4 partials. Worker `status_claimed` values were ignored. No live re-fetch, login, trial, paid API, tool implementation, or workflow-state edit was performed in this packet.

Claim tags: `verified_source_observation`, `vendor_claim`, `hypothesis`, `unavailable`.

`verified_source_observation` means a public page displayed the named feature, plan limit, or URL. It does not mean the product was run. Scores, prices, index sizes, collection methods, and outcome numbers remain `vendor_claim` unless noted. OSS mappings are `hypothesis` traced to A2 shortlist decisions. Integration work/cost bands are `hypothesis`. This file is not an A5 buy/reuse/build decision and does not recommend purchasing any product.

This matrix records publicly documented capabilities, comparable OSS techniques, and defer/reject reasons. It does not copy proprietary implementation and does not treat undocumented internals as facts.

---

## Task contract

**Objective.** Consolidate A4 commercial public-feature research into a traceable capability matrix covering Snezzi and the named comparison vendors.

**Allowed inputs.** A4 prompt; GOALS E03–E09; the A4 partials and result YAML files; A2 `shortlist.yaml`; A3 rejected-tactic and missing-evidence sections.

**Expected outputs.** This file and `research/commercial/A4-T04.result.yaml`.

**Non-goals.** Login or trials; paid APIs; copying proprietary scoring, crawl, or collection internals; implementing tools; editing workflow state; A5 prioritization as a final engine scope.

**Acceptance.** Snezzi explicitly covered; Ahrefs, Semrush, Surfer, Clearscope, MarketMuse, BrightLocal, Otterly, Profound, and Peec covered from public evidence or labeled unknown; each claimed feature has a source URL, documented feature, evidence quality, A2-traced OSS mapping, estimated integration work/cost, defer or reject reason, and small-startup appropriateness; limitations of publicly observable behavior stated; no undocumented internals claimed as facts.

---

## Reconciliation notes

Partial workers claimed `PASS`. Those claims are not used as a gate. Source-level issues were kept visible:

| Issue | What the partials actually record | Synthesis treatment |
|---|---|---|
| Profound official URL | GOALS register lists `https://www.profound.com/` with a verify note. A4-T03 found that URL is a chooser page. Official AI-visibility vendor site is `https://www.tryprofound.com/`. | Correction recorded. Features below cite `tryprofound.com`. |
| MarketMuse packaging | Homepage and pricing URL both showed “MarketMuse is now part of Siteimprove.ai,” with late-2024 acquisition copy. No standalone prices. | Acquisition note kept. Current catalog and price stay `unavailable`. |
| BrightLocal countries | Pricing FAQ: platform works in the USA, UK, Canada, and Australia. India is not listed. | Country coverage limitation kept. Material for a Bengaluru use case. |
| Snezzi public discrepancies | Help vs marketing disagree on prompt schedule, AI Visibility averaging, competitor-count cap, decay thresholds, prompt archive, and content-viewer edit rights. | Both public texts recorded. Neither treated as tested behavior. |
| Clearscope AI engines | Homepage names Google, ChatGPT, Gemini, Claude. Pricing query tracking names ChatGPT and Gemini. | Coverage left unresolved. |
| BrightLocal AI engines | Tracker FAQ: ChatGPT, Google AI Mode, Google AI Overviews. Platform FAQ also names Perplexity. Homepage free-tool copy names ChatGPT and Google AI Mode. | Dedicated tracker FAQ treated as the most specific public list. Other lists remain vendor-page conflicts. |
| Profound engine count | AEI FAQ: up to 9 engines. Pricing: up to 11. | Conflict recorded. |
| Otterly currency | Homepage/features say $29. Pricing fetch showed €29 / €189 / €489. FAQ: USD or EUR excluding tax. | Both displays recorded. |
| Ahrefs billing cadence | $129 / $249 / $449 cards were not unambiguous as monthly vs annual-equivalent in retrieved markdown. | Cadence labeled needing a later check before any purchase discussion. |
| Surfer prices | Regular, yearly-billed, and Cyber Week figures appeared together. | Standing list prices used as recorded; promotional figures not treated as standing prices. |
| Semrush Adobe acquisition | Homepage states Adobe completed acquisition. Not independently verified in A4-T02. | Left as `vendor_claim`. |
| A2 runtime | `shortlist.yaml` records `runtime_tested: false`. | OSS mappings stay untested hypotheses. |
| A3 missing data | Free policy-safe Google rank/volume, free third-party backlink index, multi-provider GEO logs, and local-pack monitoring were unavailable in A3. | Those gaps constrain commercial-feature reuse below. |

No logged-in product UI, scoring formula, crawl schedule, or live ranking/citation run is treated as observed.

---

## Official URL and vendor-status notes

| Vendor | Register / assigned URL | Status on 2026-12-19 | Tag |
|---|---|---|---|
| Snezzi | https://snezzi.com/ ; https://docs.snezzi.com/ | Both reachable. `docs.snezzi.com` served the same public help centre as `https://snezzi.com/help/`. Canonical help text: `https://snezzi.com/help/llms-full.txt`. | `verified_source_observation` |
| Ahrefs | https://ahrefs.com/ | Official vendor site. `/features` and `/all-tools` returned 404. | `verified_source_observation` |
| Semrush | https://www.semrush.com/ | Official vendor site. Homepage Adobe-acquisition statement is `vendor_claim`. | mixed |
| Surfer | https://surferseo.com/ | Official vendor site. Docs landing was a category index. | `verified_source_observation` |
| Clearscope | https://www.clearscope.io/ | Official vendor site. `/features` 404; `/docs` sign-in wall; `help.clearscope.io` 500. | `verified_source_observation` |
| MarketMuse | https://www.marketmuse.com/ | Public homepage and pricing URL presented a Siteimprove.ai acquisition notice. Help centre still lists article titles. | `verified_source_observation` |
| BrightLocal | https://www.brightlocal.com/ | Official vendor site. | `verified_source_observation` |
| Otterly | https://www.otterly.ai/ | Official OtterlyAI vendor site. | `verified_source_observation` |
| Profound | GOALS: https://www.profound.com/ (verify) | **Correction:** `https://www.profound.com/` is a chooser. Market research moved to `profound.marketresearch.com`. Current official AI marketing / AEO vendor site is **https://www.tryprofound.com/**. | `verified_source_observation` |
| Peec | https://www.peec.ai/ | Official Peec AI vendor site. | `verified_source_observation` |

---

## Evidence-quality scale

| Quality | Meaning in this matrix |
|---|---|
| High (public docs) | Help, support, or docs text describes a workflow, field, or published formula. Still a vendor document, not a product test. |
| Medium | Feature is named on marketing or pricing pages. Workflow steps, engine lists, or limits may be thin or conflicting. |
| Low / vendor claim | Outcome stats, index sizes, collection-method superiority, citation-likelihood, or “#1” claims. |
| Unavailable | Not shown on fetched public pages, login-gated, or only a feature name with no documented behavior. |

---

## A2 OSS mapping legend

A2 decisions used below. Runtime was not tested in A2 or A4. Mappings are reuse hypotheses, not verified substitutes.

| A2 id | Decision | Role in this matrix |
|---|---|---|
| adbar/trafilatura | shortlist | Public/own-site text extraction. Page terms, not rankings. |
| unclecode/crawl4ai | shortlist | Public page fetch/extract. Robots on; no stealth; no Google-search crawler. Cloud `/serp` off unless approved. |
| microsoft/playwright | shortlist | Rendered HTML companion. Do not crawl search engines. |
| StJudeWasHere/seonaut | shortlist | Self-hosted HTML technical audit and link extraction. No JSON-LD reporter, no CWV, no JS renderer. |
| GoogleChrome/lighthouse | shortlist | Lab LCP/INP/CLS, basic SEO, a11y. Lab metrics are not field CWV. |
| GoogleChrome/lighthouse-ci | shortlist | Repeatable Lighthouse runs. |
| MaartenGr/KeyBERT | shortlist | Term/keyphrase extraction from supplied text. Scores are not difficulty or rank. |
| huggingface/sentence-transformers | shortlist | Embedding backbone for KeyBERT and similarity/clustering. |
| ZensInk/zens-ink-seo-package | shortlist | Thin CLI: competitor sitemap topic compare, site audit, content QC, GSC search performance. Rank tracker needs Serper. |
| AgriciDaniel/claude-seo | shortlist | Extract scripts/checklists for briefs, sitemap, schema parse. Do not adopt Claude-only orchestration. Paid extensions off unless approved. |
| scrapinghub/extruct | shortlist | Structured-data extraction. Does not validate schema.org or Google rich results. |
| every-app/open-seo | optional_adapter | Paid DataForSEO path for ranks, volume, SERP competitors, backlinks. Not a free default. Approval required. |
| every-app/open-seo competitor-analysis skill | optional_adapter | Workflow reference only if ranking rows stay labeled as provider ranks. |
| MaartenGr/BERTopic | defer | Heavier clustering stack. Not required if KeyBERT plus sentence-transformers cover the first E05 slice. |
| zubair-trabzada/geo-seo-claude | defer | Overlaps claude-seo; unsourced GEO metrics; citability is heuristic. |
| towfiqi/serpbear | defer | Rank data depends on scrapers, proxies, or paid APIs. Google HTML scraping conflicts with project crawl boundary. |
| upgrade-ventures/upgradeseo | defer | Stale platform; prefer thin libraries plus honesty contract. |
| firecrawl/firecrawl | defer | AGPL core; overlap with Crawl4AI + Trafilatura. |
| RankSpotAI/awesome-seo-agent-skills | defer | Bibliography, not an implementation. |
| octopusOn/seo-keyword-research | defer | Assigned repo is a docs stub. |
| foverse/seoverse | reject | OpenSEO derivative; MCP defaults to hosted OpenSEO. |

A2 remaining gaps that commercial features cannot close for free: policy-safe Google ranking and search-volume data; third-party backlink indexes; repeatable multi-provider GEO citation observation; local listing / map-pack monitoring at runtime.

First-party sources that are not OSS substitutes: Google Search Console, GA4, Google Business Profile.

---

## A3 constraints applied to commercial reuse

From `research/community/findings.md` sections 4 and 5 only:

- Vendor Domain Rating, Authority Score, keyword difficulty, and AI visibility scores are vendor metrics, not Google metrics.
- Vendor case studies are not proof of traffic or citation gains.
- Scraping Google results for rank checks without permission is prohibited.
- Buying or paying for local rank is rejected. Fake, paid, or incentivized reviews are prohibited.
- Doorway city pages and scaled unoriginal AI page sets are prohibited.
- Buying a placement because an assistant currently cites the page is a policy risk plus unstable-citation evidence.
- A one-day citation check is not a GEO result.
- llms.txt and special schema are not Google Search requirements.
- Missing evidence that still applies: no Search Console / GBP login; no free policy-safe Google rank or volume data; no free third-party backlink index; no engine-run multi-provider GEO benchmark; local pack / map monitoring still open.

These constraints reject copying commercial rank-scrape, paid-link, fake-review, or doorway workflows even when a vendor names them.

---

## Vendor coverage index

| Vendor | Covered in this matrix | Public price shown 2026-12-19 | Small-startup appropriateness (hypothesis) |
|---|---|---|---|
| Snezzi | Yes, required workflows plus named extras | Growth $500/mo or $5,000/yr; trial $10; done-for-you from $1,999/mo | Poor buy fit at public Growth price. Useful as an AI-visibility + brand-policy + brief workflow reference. English-only article writing is a public limit. |
| Ahrefs | Yes | Free; Starter $29/mo; Lite $129/mo; Standard $249/mo; Advanced $449/mo; add-ons | Strong public reference for competitor, backlink, rank, and audit names. Lite+ is likely disproportionate unless paid data is later approved. |
| Semrush | Yes | Free demo; SEO $139/mo or $117.33/mo annual; higher plans listed | Only A4-T02 vendor whose public pages name listings, local rankings, reviews, and GBP. Paid SEO plan is still high. Local KB article bodies were not retrieved. |
| Surfer | Yes | Discovery $49/mo billed yearly; higher plans listed | Closest public E07 brief/score/topical-map/decay reference in A4-T02. Local listings and backlink index not documented on retrieved pages. |
| Clearscope | Yes | Essentials $129/month; Business $399/month | Clean public E07 loop and optional local draft targeting. High floor for a small local startup. |
| MarketMuse | Yes, with acquisition and catalog gaps | `unavailable` on retrieved pages | Cannot evaluate current price or standalone packaging. Historical content-planning reference only. |
| BrightLocal | Yes, including country limit | Track $41/mo or $31/mo annual (1 location); Manage/Grow higher; citations extra | Lowest public local-SEO list price in A4, but platform countries listed are USA, UK, Canada, Australia. India unlisted. |
| Otterly | Yes | Lite €29 or $29 depending on page; Standard/Premium higher | Lowest public AI-visibility entry price in A4-T03. No GBP/citation/geo-grid workflow documented. |
| Profound | Yes, with official-URL correction | Enterprise custom only; Starter/Growth retired September 2026 | Not a small-startup self-serve product on current public pricing. |
| Peec | Yes | Starter $95/mo; Pro $245/mo; Advanced $495/mo | Paid AI-visibility product. Local GEO is named but unspecified. Traditional local SEO not documented. |

---

## Required workflow matrix

Each row is a claimed or missing commercial capability. Integration work/cost is a qualitative hypothesis for a thin engine adapter, not a vendor implementation estimate. Software cost for shortlisted OSS is license-free; data cost is stated separately.

### 1. Brand knowledge (E07 adjacent)

| Vendor | Source URL | Documented feature | Evidence quality | Candidate OSS mapping (A2) | Estimated integration work/cost | Defer or reject reason | Small-startup appropriateness |
|---|---|---|---|---|---|---|---|
| Snezzi | https://snezzi.com/help/approve-your-brand-policy/ ; https://snezzi.com/features/brand-context/ | Approved brand policy: identity, tone, allowed claims, CTA, sites never to link. Generation from website, up to 5 guideline links, up to 5 files, or free-text. Feature page adds markdown policy/reference/memory files and claim verdicts. | High for help how-to. Feature-page extras are `vendor_claim`. In-app behavior unrun. Storage and model internals `unavailable`. | Hypothesis: `adbar/trafilatura` or `unclecode/crawl4ai` for own-site fact extraction. A local markdown policy file is a process choice, not an OSS product. | Low engineering if limited to extract + human-edited policy file. $0 software. No paid data required. | Do not copy Snezzi policy schema, claim-checker, or versioning internals. Feature-page “no audit log / no SSO” is vendor copy, not an engine requirement. | Appropriate as a process: a small startup can keep a human-approved fact/policy file. Buying Snezzi for this alone is disproportionate at $500/mo. |
| Surfer | https://surferseo.com/ ; https://surferseo.com/pricing/ | Brand Knowledge / custom knowledge named on plans. | Medium. Named on public pages; workflow depth not retrieved from docs articles. | Same extraction hypothesis as Snezzi. No A2 product implements Surfer Brand Knowledge. | Low for a local policy file. Surfer product cost is the listed plan price if purchased. | Do not infer Surfer knowledge-store internals. | Useful as a requirements name. Purchase not justified by this matrix. |
| Peec | https://www.peec.ai/ ; https://docs.peec.ai/intro-to-peec-ai | Brand profile built from the website; customer-set facts used later for fact-check. | Medium. Named on homepage/docs. Profile-generation internals `unavailable`. | `adbar/trafilatura` for public website text. Fact-check against a local fact list is a process, not an A2 GEO collector. | Low for fact-file + extraction. Peec Starter $95/mo if purchased. | Do not treat Peec fact-check as measured accuracy. | Fact file is appropriate. Buying Peec for brand profile alone is optional and paid. |
| Ahrefs, Semrush, Clearscope, MarketMuse, BrightLocal, Otterly, Profound | Retrieved vendor pages in A4-T02/T03 | No Snezzi-style approved brand-policy workflow was documented in the partials. Profound Agents mention briefs and claimed human approval; that is content-agent marketing, not a documented brand-policy object. | `unavailable` for a dedicated brand-knowledge workflow on those vendors in this sample. | Same local policy-file process if needed. | n/a for undocumented vendor features. | Do not invent a brand-knowledge product for vendors that did not document one. | A small startup still needs confirmed brand facts (Phase B), independent of these vendors. |

### 2. SERP and competitor gaps (E05)

| Vendor | Source URL | Documented feature | Evidence quality | Candidate OSS mapping (A2) | Estimated integration work/cost | Defer or reject reason | Small-startup appropriateness |
|---|---|---|---|---|---|---|---|
| Snezzi | https://snezzi.com/help/manage-competitors/ ; https://snezzi.com/help/read-ai-sources/ ; https://snezzi.com/help/read-traffic/ ; https://snezzi.com/features/ai-competitor-analysis/ | AI-answer competitor list, share of voice, Sources gaps, listicles naming a competitor but not the brand. Search Console traffic tables when connected. Classic Google SERP occupant / keyword-gap screen is **not** documented in help. Feature-page gap tiers and “no competitor cap” are `vendor_claim` and conflict with help “three to five.” | High for help AI-gap workflow. Classic SERP-gap: `unavailable`. Volume source and query fan-out collection: `unavailable`. | Public competitor pages: `unclecode/crawl4ai`, `adbar/trafilatura`, `microsoft/playwright`. First-party queries: Search Console. Third-party SERP rows: `every-app/open-seo` optional paid adapter. `towfiqi/serpbear` deferred. `ZensInk` `competitor_gap.py` compares sitemap topics, not rankings. | Medium for public-page extraction + GSC. Paid SERP adapter only with approval. Google HTML scrape rejected. | Reject permissionless Google SERP scraping (A3). Do not treat Snezzi AI share of voice as a Google rank. Do not infer fan-out collection internals. | AI citation-gap lists are relevant to GEO. A small local startup still needs first-party GSC and public competitor pages more than a $500/mo platform. |
| Ahrefs | https://ahrefs.com/site-explorer ; https://ahrefs.com/pricing | Site Explorer organic/AI traffic, top pages/keywords, backlink profile. Keywords Explorer named; clustering, intent, SERP comparison listed on Standard+. | Medium for feature names. Traffic/rank numbers and index sizes are `vendor_claim`. UI unobserved. | Same public-page extractors. Ranked competitor keywords need a paid provider or later approved adapter. Keep extracted terms distinct from vendor ranks (E05). | Public-page path: medium, $0 data. Ahrefs Lite $129/mo if purchased. OpenSEO/DataForSEO: paid, approval required. | Do not treat Ahrefs KD, traffic estimates, or DR as Google metrics (A3). Do not scrape Ahrefs or Google. | Reference for competitor-page questions. Paid index is optional, not a free default. |
| Semrush | https://www.semrush.com/features/ | Competitor analysis of traffic, rankings, AI citations, ads. Keyword research with difficulty and traffic potential. | Medium for names. Metric meaning `vendor_claim`. | Same as Ahrefs. | Same split: free public pages vs paid rank/volume. Semrush SEO plan $117–$139/mo if purchased. | Same A3 vendor-metric rejection. | Broad public catalog. Cost is high for a small local startup. |
| Surfer | https://surferseo.com/content-editor/ ; https://docs.surferseo.com/ | Organic Competitors defined as top 10 Google pages for the chosen SERP location plus top-cited AI pages. | High for the documented definition. Ranking truth `vendor_claim`. Docs article bodies not retrieved. | Extract those public competitor URLs with Crawl4AI/Trafilatura/Playwright after a lawful URL list exists. Do not copy Surfer’s SERP collection. | Medium once URLs are known. Obtaining Google top-10 without a paid/approved source remains an A2/A3 gap. | Reject building a Google SERP scraper to imitate Surfer. | Useful definition: content comparison uses public competitor pages. Rank collection stays out of the free path. |
| Clearscope | https://www.clearscope.io/support/getting-started-content-reports | Draft setup: query, locale, optional city/state/region; analyze top-ranking pages. Support copy says top 30 desktop and mobile pages and “simulates a real search.” | High for documented report setup. “Simulates a real search” is `vendor_claim` about internals. | Same public-page extraction after a lawful URL list. | Medium for extraction. SERP URL discovery remains gapped without paid/approved data. | Do not record Clearscope’s claimed search simulation as a known internal. | Optional local targeting is relevant to city queries. Essentials $129/month is a high floor. |
| MarketMuse | https://www.marketmuse.com/ | Acquisition page claims topic authority and competitor gaps now inside Siteimprove.ai Content Strategy agents. | Low. Current standalone catalog `unavailable`. | Cannot map a current MarketMuse UI. Public competitor-page extraction remains the free path. | Unknown product cost. Extraction path unchanged. | Defer any MarketMuse/Siteimprove buy evaluation until a current public catalog and price exist. | Not evaluable for a small startup from current public MarketMuse pages. |
| BrightLocal | https://www.brightlocal.com/pricing/ ; https://www.brightlocal.com/platform/ | Local rank tracker vs up to four competitors; GBP competitor benchmark. | Medium-high for named local competitor tracking. Accuracy unmeasured. | No A2 shortlist tool monitors local pack. A2 remaining gap: local listing / map-pack monitoring. | Runtime local-rank monitoring: deferred. Public GBP/page checks are a later Phase B process. | Do not scrape Google Maps. Country coverage excludes India on the pricing FAQ. | Local competitor tracking is relevant, but BrightLocal’s listed countries do not include India. |
| Otterly, Profound, Peec | A4-T03 vendor URLs | Competitor comparison is documented for AI mentions/citations/share of voice, not as a classic Google SERP gap tool. | Medium for AI competitor comparison. Classic SERP gap `unavailable` on fetched pages. | AI competitor lists are operator-supplied. Public page extraction still applies to cited URLs. Multi-engine collection has no shortlisted free OSS (A2 gap). | AI tracking: high / paid if buying. Public cited-page extraction: medium. | Do not infer collection internals from vendor “browser capture” or “UI scraping” claims. | AI competitor mention comparison is relevant to E09. Buying is optional and paid. |

### 3. Content briefs and scoring (E07)

| Vendor | Source URL | Documented feature | Evidence quality | Candidate OSS mapping (A2) | Estimated integration work/cost | Defer or reject reason | Small-startup appropriateness |
|---|---|---|---|---|---|---|---|
| Snezzi | https://snezzi.com/help/create-articles/ ; https://snezzi.com/help/review-briefs/ ; https://snezzi.com/help/understand-content-score/ | Brief with angle, outline, sources; admin approval. 17-check, 100-point score in four groups. Help says the score estimates citation likelihood and does not use rankings or traffic; higher score does not guarantee citation. Score “being turned on account by account.” | High for help workflow and published check names/weights. Citation-likelihood is `vendor_claim`. How “first-hand experience” or entity checks are detected: `unavailable`. | Hypothesis: `AgriciDaniel/claude-seo` and `ZensInk/zens-ink-seo-package` brief/QC checklists. Neither was compared to Snezzi’s 17 checks. Term coverage can use KeyBERT on extracted competitor text. | Medium for a checklist brief + human review. $0 software. Do not reproduce the 17-check weights as if they were engine truth. | Reject treating any content score as a citation or ranking guarantee (Snezzi help itself says no guarantee; A3 rejects vendor scores as Google metrics). Do not copy scoring internals. | Brief + human approval is appropriate. Automated citation-likelihood scoring is optional and unvalidated. Buying Snezzi is not required. |
| Surfer | https://surferseo.com/content-editor/ ; https://surferseo.com/pricing/ | Content Editor, Content Score, outline builder, NLP terms, entity extraction, guidelines from organic competitors. | Medium-high for names. “500+ web and AI signals” and score-to-rank correlation: `vendor_claim` / `unavailable`. | Same checklist + KeyBERT/sentence-transformers term comparison. Do not copy Content Score. | Medium. Surfer Discovery $49/mo billed yearly if purchased; AI tracking excluded on that plan. | Do not adopt Surfer score weights or “Humanizer” claims. | Public workflow is a strong E07 requirements reference for a small startup that writes original pages. |
| Clearscope | https://www.clearscope.io/ ; https://www.clearscope.io/support/getting-started-content-reports | Discover questions; draft report with suggested terms, importance, typical uses, Content Grade, competitor outlines, audience questions, word count, reading level, citable sources, term map. | High for documented report fields. Grade formula `vendor_claim`. | KeyBERT for terms from extracted pages; claude-seo / zens-ink checklists for brief structure. Word count is a report field, not a ranking target (A3 rejects magic word count). | Medium. Clearscope Essentials $129/month if purchased. | Reject magic word count as a ranking tactic. Do not copy grade formula. | Report-field list is useful even without purchase. Price and caps are high. |
| Semrush | https://www.semrush.com/features/ | Generate articles from a brief; optimize existing content. | Medium. Content Toolkit KB listed “1 article”; brief depth thinly documented. | Same checklist path. | Medium. Paid Semrush if purchased. | Do not infer Semrush brief internals from a one-article KB listing. | Secondary reference. Local+SEO suite cost is high. |
| Ahrefs | https://ahrefs.com/pricing | Content Explorer on Standard+; AI Content Helper / Grader / Inventory in Content Kit add-on from $99/mo. | Medium for names and add-on price. | Same checklist path. Content Explorer is a paid index, not an OSS substitute. | Paid add-on if purchased. Free path is briefs from extracted pages + GSC. | Do not treat Ahrefs content grades as ranking evidence. | Add-on stack is costly. |
| MarketMuse | https://www.marketmuse.com/ ; https://help.marketmuse.com/ | Acquisition FAQ claims briefs and topic clusters remain. Help titles include Content Optimization and Configure Your Document. Brief-creation help URL 404’d. | Low. Article bodies `unavailable`. | Historical reference only. Current mapping `unavailable`. | Unknown. | Defer until current public docs and price are retrieved. | Not currently evaluable. |
| Peec | https://www.peec.ai/ | Ranked recommendations; optional CMS push and Peec Agent drafts with approval. | Medium. Named; brief schema not documented on fetched pages. | Human-approved drafts remain a process. No A2 tool is a Peec agent. | Peec plan cost if purchased. | Do not copy agent internals. | Draft approval is appropriate; buying Peec for briefs is optional. |
| Profound | https://www.tryprofound.com/ ; https://www.tryprofound.com/features | Agents / AI Marketer: briefs, content drafts, CMS staging, claimed human approval. | Medium / `vendor_claim`. Enterprise-only public plan. | Same human-approval process. | Enterprise custom. Not a small-startup self-serve cost. | Defer Profound content agents for a small local startup on current public packaging. | Poor fit on current public pricing. |
| BrightLocal, Otterly | A4-T03 pages | Content briefs/scoring as an E07 editor were not documented. Otterly names a content audit and recommendations inside GEO audit. | Otterly content audit: medium name-only. BrightLocal: `unavailable` for content briefs. | Lighthouse/seonaut for technical content-adjacent checks, not commercial content scores. | n/a for undocumented brief products. | Do not invent brief products. | Local/GEO tools are not E07 brief substitutes. |

### 4. Topic clusters (E05, E07)

| Vendor | Source URL | Documented feature | Evidence quality | Candidate OSS mapping (A2) | Estimated integration work/cost | Defer or reject reason | Small-startup appropriateness |
|---|---|---|---|---|---|---|---|
| Snezzi | https://snezzi.com/help/ ; https://snezzi.com/tools/keyword-clustering-tool/ | In-product cluster planner **not** documented in help. Free public tool groups pasted keywords by shared terms after stop-word removal; page says term clusters are not SERP clusters. | In-product: `unavailable`. Tool page: high observation; tool not run. | `MaartenGr/KeyBERT` + `huggingface/sentence-transformers`. `MaartenGr/BERTopic` deferred. | Low-medium for term grouping of an operator-supplied keyword list. $0 after local model download. SERP clustering needs rank data the free path does not have. | Do not present term clusters as SERP clusters (Snezzi’s own tool page says this). Do not treat grouping as search demand. | Appropriate free technique for a small startup with a seed list. Seed volumes remain hypotheses (A3). |
| Surfer | https://surferseo.com/ | Topical Map for content clusters. | Medium. Named; clustering method `unavailable`. | Same KeyBERT/sentence-transformers hypothesis. | Low-medium. Surfer plan cost if purchased. | Do not copy Topical Map internals. | Useful public name for E05/E07 planning. |
| Ahrefs | https://ahrefs.com/pricing | Keyword clustering listed on Standard+ plan table. | Medium. Method `unavailable`. | Same. Ahrefs clustering is a paid-index feature. | Paid if purchased. Free term clustering still possible on a supplied list. | Do not treat vendor clusters as measured demand. | Standard+ is expensive. |
| MarketMuse | https://www.marketmuse.com/ | Acquisition FAQ: content plans, briefs, and topic clusters remain in MarketMuse. | Low / `vendor_claim`. | Current method `unavailable`. | Unknown. | Defer. | Not evaluable. |
| Clearscope, Semrush, BrightLocal, Otterly, Profound, Peec | Retrieved pages | Topic-cluster planners were not documented in the A4 partials for these vendors. Semrush keyword research is named; clustering method was not retrieved. Peec “topics” are prompt topics, not a documented SEO cluster planner. | `unavailable` or name-only. | Operator keyword list + KeyBERT if clustering is later approved. | n/a | Do not invent cluster products. | A small startup can cluster a human-reviewed seed list without these products. |

### 5. Internal links (E07)

| Vendor | Source URL | Documented feature | Evidence quality | Candidate OSS mapping (A2) | Estimated integration work/cost | Defer or reject reason | Small-startup appropriateness |
|---|---|---|---|---|---|---|---|
| Snezzi | https://snezzi.com/help/understand-content-score/ | Content-score check: up to four own-site links, 6 points. No recommendation workflow, orphan finder, or suggested in-body targets in help. | High for the score check. Recommendation workflow: `unavailable`. | `StJudeWasHere/seonaut` and `unclecode/crawl4ai` for own-site crawl and link extraction. | Medium for crawl + human-reviewed link suggestions. $0 software. | Do not copy the 6-point rule as an engine requirement. Do not claim Snezzi has a recommender that help does not document. | Own-site link inventory is appropriate and cheap. Automated insertion is unnecessary for a small site. |
| Surfer | https://surferseo.com/pricing/ ; https://surferseo.com/content-editor/ | 1-click Internal Linking on Pro and above. | Medium-high for plan-gated name. Behavior unobserved. | Same crawl/extract path. Suggestions stay human-reviewed. | Medium. Surfer Pro yearly-billed $182 if purchased. | Do not copy 1-click insertion internals. | Human-reviewed suggestions are enough for a small local site. |
| Semrush | https://www.semrush.com/prices/ | Internal-link automation mentioned in a customer quote, not as a named small-plan feature. | Low. Quote is `vendor_claim`. | Same. | n/a | Do not treat a testimonial as a documented feature. | Not a documented small-plan capability. |
| Ahrefs, Clearscope, MarketMuse, BrightLocal, Otterly, Profound, Peec | Retrieved pages | No internal-link recommendation product was documented in the partials. Site-audit “broken links” (Semrush/Ahrefs/BrightLocal adjacent) is a different job. | `unavailable` for recommenders. Broken-link audit names are medium where listed. | seonaut for broken/internal link inventory. | Low-medium for audit inventory. | Keep audit vs recommendation distinct. | Link inventory is appropriate. |

### 6. Backlink gaps (E08)

| Vendor | Source URL | Documented feature | Evidence quality | Candidate OSS mapping (A2) | Estimated integration work/cost | Defer or reject reason | Small-startup appropriateness |
|---|---|---|---|---|---|---|---|
| Snezzi | https://snezzi.com/help/build-backlinks/ ; https://snezzi.com/help/read-ai-sources/ | Off-Page placements, guest-post/listicle prospects, directory listings, optional outreach. Sources Gaps are citation/mention gaps. Help FAQ: Snezzi does not pay for links. Classic backlink-index gap matrix is **not** documented. DR shown; Domain Authority used when DR unknown. Competitor feature page names Ahrefs Domain Rating. | High for Off-Page/citation-gap help. Classic index gap: `unavailable`. DR source details: `vendor_claim`. | No A2 free third-party backlink index (A2 remaining gap; A3 missing evidence). `every-app/open-seo` optional paid adapter. Manual prospect lists from cited public pages are a process. | Citation-gap list from operator-collected AI answers or public pages: medium, policy-bound. Paid backlink index: approval + cost. | Reject paid ranking links, link exchanges, and buying a placement because an assistant cites the page (A3). Do not treat DR as a Google metric. Outreach that pays for links is out of scope. | Manual mention/citation prospecting is appropriate. A paid backlink index is optional. Automated outreach is not a small-startup default. |
| Ahrefs | https://ahrefs.com/site-explorer ; https://ahrefs.com/pricing | Site Explorer backlink profile; broken backlinks on Standard+. | Medium for names. Index size `vendor_claim`. Accuracy `unavailable`. | Paid index. OpenSEO optional adapter. GSC links report is first-party and was not opened in A3. | Ahrefs Lite $129/mo+ if purchased. Free path cannot recreate the index. | Same paid-link rejection. Do not scrape Ahrefs. | Useful reference. Paid index is disproportionate unless later approved. |
| Semrush | https://www.semrush.com/features/ | Backlink analysis and LLM citation gaps. | Medium for names. | Same paid-index gap. Citation gaps can be listed from observed AI answers when a lawful collection path exists. | Same split. | Same. | Same. |
| Surfer, Clearscope, MarketMuse, BrightLocal, Otterly, Profound, Peec | Retrieved pages | Classic backlink-index gap tools were not documented. BrightLocal documents citation accuracy/opportunity gaps for local listings, which is a local-citation job, not a web backlink index. Peec/Otterly/Profound document AI source/citation analysis. | Local citations: BrightLocal medium-high. Web backlink index: `unavailable` on these vendors’ retrieved pages. | BrightLocal-style local citations are not an A2 OSS runtime (remaining gap). AI source lists are operator-reviewed public URLs. | Local citation monitoring: deferred at runtime. | Keep local NAP citations distinct from web backlinks. | Local citation accuracy matters for E08; web backlink indexes are optional. |

### 7. Content decay (E07)

| Vendor | Source URL | Documented feature | Evidence quality | Candidate OSS mapping (A2) | Estimated integration work/cost | Defer or reject reason | Small-startup appropriateness |
|---|---|---|---|---|---|---|---|
| Snezzi | https://snezzi.com/help/refresh-decaying-articles/ ; https://snezzi.com/features/content-decay-monitoring/ | Refresh queue: live ≥90 days; weekly checks; GSC ranking/traffic when connected; reasons include ranking drop, off page 1, traffic drop, lost AI citations, stale. Published score thresholds. Feature page publishes different Monday/watch details. Refresh tab not on every account. | High for help thresholds. Feature-page schedule: `vendor_claim` and conflicting. Neither run. | No A2 shortlist tool verified as a decay monitor. Decay signals can be computed from authorized first-party Search Console rows. AI-citation decay needs a GEO observation path that A2 left open. | Medium once GSC is authorized. $0 software. Without GSC, ranking/traffic decay is `unavailable`. | Do not copy Snezzi’s unpublished detection internals. Do not treat lost AI citations as a one-day GEO result (A3). | Appropriate when GSC exists and pages are old enough. A 90-day window is a vendor rule, not an engine requirement. |
| Surfer | https://surferseo.com/ ; https://surferseo.com/content-editor/ | Content Audit; Rank Drop Detection / alerts; refresh suggestions. | Medium for names. GSC behavior unobserved. | Same GSC-first path. | Medium with GSC. Surfer plan if purchased. | Do not infer rank-drop collection internals. | Useful public name. |
| Clearscope | https://www.clearscope.io/ | Search Console connection; saved views for content decay and striking-distance queries. | Medium. Actual GSC behavior `unavailable`. | First-party GSC. | Medium with authorization. Clearscope $129/month if purchased. | Do not claim Clearscope GSC views were observed. | GSC decay views are appropriate; Clearscope is optional. |
| Ahrefs, Semrush | Pricing/features pages | Rank tracking and content tools named. A dedicated “content decay” workflow was not retrieved as a help article in A4-T02. | Rank tracking: medium. Decay workflow: `unavailable` or thin. | GSC first. Paid rank trackers optional. | Paid if purchased. | Do not equate rank-tracker charts with a documented decay queue. | GSC is the free first-party path. |
| MarketMuse, BrightLocal, Otterly, Profound, Peec | Retrieved pages | Content-decay queues were not documented in the partials. | `unavailable` | GSC if later authorized. | n/a | Do not invent decay products. | Same GSC path. |

### 8. AI prompt benchmarks (E09)

| Vendor | Source URL | Documented feature | Evidence quality | Candidate OSS mapping (A2) | Estimated integration work/cost | Defer or reject reason | Small-startup appropriateness |
|---|---|---|---|---|---|---|---|
| Snezzi | https://snezzi.com/help/how-ai-visibility-is-calculated/ ; https://snezzi.com/help/write-good-prompts/ ; https://snezzi.com/help/add-prompts/ ; https://snezzi.com/ | Prompts run once a day on ChatGPT, Perplexity, Claude, Google AI Mode, and Google AI Overviews. AI Visibility = mentioning prompts ÷ answered prompts × 100 on the latest completed daily run. Marketing says daily or weekly. Homepage sample uses a different average. Collection method on homepage/pricing is `vendor_claim`. Help does not document a separate factual-accuracy benchmark. | High for help formula and engine list. Schedule/average conflicts recorded. Measured GEO quality: `unavailable`. | A2 deferred `zubair-trabzada/geo-seo-claude`. No shortlisted free multi-engine prompt collector. A2 remaining gap: repeatable multi-provider GEO citation observation. `AgriciDaniel/claude-seo` GEO claims are estimates, not a citation benchmark. | High. Building a multi-engine collector has policy, personalization, and maintenance cost. Buying is paid. Manual, dated, representative prompt logs are the honest small-scale path until a collector is approved. | Separate estimates from observations (E09). Reject one-day citation checks as GEO results (A3). Do not claim Snezzi collection internals. Do not treat AI Visibility as a Google metric. | A small startup can keep a short representative prompt list and record dated observations. Daily five-engine automation is not free. $500/mo is high. |
| Ahrefs | https://ahrefs.com/brand-radar | Brand Radar: prompt tracking, AI Visibility Index, mentions, citations, sentiment. | Medium for names. 624 million prompts and collection method: `vendor_claim`. | Same A2 GEO gap. | Brand Radar from $50/mo or $199/mo index package if purchased. | Same estimate-vs-observation rule. | Optional paid. |
| Semrush | https://www.semrush.com/features/ ; https://www.semrush.com/prices/ | AI visibility across named engines; prompt research; sentiment. | Medium. 317M+ LLM prompts: `vendor_claim`. | Same. | Included at different depths on paid plans. | Same. | Optional paid. |
| Surfer | https://surferseo.com/ ; https://surferseo.com/pricing/ | Track named engines; mention gap; sentiment; cited sources. | Medium. App-vs-API collection and 30% overlap study: `vendor_claim`. | Same. | AI Search Analytics $82/mo billed yearly if purchased. Discovery plan has 0 AI prompts. | Do not adopt the unreproduced overlap study as fact. | Optional paid. |
| Clearscope | https://www.clearscope.io/ ; https://www.clearscope.io/pricing | Track AI mentions. Engine list inconsistent across pages. | Medium / unresolved coverage. | Same. | Essentials $129/month if purchased. | Leave engine coverage unresolved. | Optional paid. |
| MarketMuse | https://www.marketmuse.com/ | Acquisition page claims Google and AI answer engines and citation gaps. | Low / `vendor_claim`. | `unavailable` | Unknown. | Defer. | Not evaluable. |
| BrightLocal | https://www.brightlocal.com/local-seo-tools/local-ai-visibility/ | Location-level prompt tracking, 0–100 score, competitor comparison, source analysis, up to 20 prompts per location. Tracker FAQ engines: ChatGPT, Google AI Mode, Google AI Overviews. | High for dedicated tracker page. Engine-list conflicts recorded. Accuracy unmeasured. | Same A2 GEO gap. Location-level local AI is closer to E08+E09 than brand-only trackers. | BrightLocal Track from $31–$41/mo if the country is supported. Runtime collector otherwise deferred. | Country coverage limitation applies. Do not treat the 0–100 score as a Google metric. | Relevant to local AI questions, but India is not a listed platform country. |
| Otterly | https://help.otterly.ai/what-is-otterly.ai ; https://otterly.ai/features ; https://otterly.ai/pricing | Prompt library, country context, daily or weekly engine queries, mention vs citation, competitor comparison, GEO crawl/content audit. Broad engine list on marketing pages. | High for help workflow. Neutrality and outcome stats: `vendor_claim`. Detection accuracy: `unavailable`. | Same A2 GEO gap. GEO audit crawl checks can later use seonaut/lighthouse/playwright for own-site crawlability, which is not citation tracking. | Lite €29/$29 if purchased. Building equivalent multi-engine collection: high. | Personalization gap is vendor-stated. Do not claim Otterly answers match a logged-in user. | Strongest public E09 workflow documentation in A4-T03. Still paid. City-level local mode not documented. |
| Profound | https://www.tryprofound.com/features ; https://www.tryprofound.com/features/answer-engine-insights ; https://www.tryprofound.com/pricing | Prompt Volumes, Answer Engine Insights, citation sources, competitor comparison, FactCheck, daily Enterprise tracking. Browser-capture and 1.3B+ conversations: `vendor_claim`. | Medium-high for named workflow. Engine count 9 vs 11 conflict. Current price custom only. | Same A2 GEO gap. FactCheck-style checks against a local fact list are a process, not a shortlisted collector. | Enterprise custom. Not self-serve. | Defer for small-startup buy. Do not treat browser-capture claims as inspected internals. Official site is tryprofound.com. | Poor current public fit. |
| Peec | https://peec.ai/product/ai-visibility ; https://docs.peec.ai/intro-to-peec-ai ; https://peec.ai/pricing | Daily prompt runs; visibility, position, sentiment, share of voice; source analysis; fact-check against customer-set facts. Docs claim UI scraping rather than official APIs. | High for metric names and docs definitions. UI-scraping: `vendor_claim`. Accuracy `unavailable`. | Same A2 GEO gap. Fact list is local. | Starter $95/mo if purchased; 3 models; 1 country. | Do not inspect or copy scrapers. Terms compliance of UI scraping was not evaluated. | Paid. Fact-check against confirmed brand facts is relevant to E09/G08 later. |

### 9. Local searches (E08)

| Vendor | Source URL | Documented feature | Evidence quality | Candidate OSS mapping (A2) | Estimated integration work/cost | Defer or reject reason | Small-startup appropriateness |
|---|---|---|---|---|---|---|---|
| Snezzi | https://snezzi.com/help/how-ai-visibility-is-calculated/ ; https://snezzi.com/help/add-prompts/ ; https://snezzi.com/help/connect-google-business-profile/ ; https://snezzi.com/pricing/ | Prompt country; Maps listings inside AI Mode/AI Overviews recorded separately; GBP locations, reviews, search terms, nearby competitors, suggested local AI questions. Local-pack rank tracking, directory citation consistency beyond Listings, and Kannada/English demand: not documented. Articles written in English today (`vendor_claim` on pricing). | High for help local workflows. Homepage “6 X AI mentions” is `vendor_claim`. | GBP is first-party, not OSS. Own-site local landing-page audit: `StJudeWasHere/seonaut`. A2 remaining gap: local listing / map-pack monitoring. | GBP connection requires authorization. Own-site audit: medium, $0. Map-pack monitoring: deferred. | Reject doorway city pages, fake addresses, keyword-stuffed GBP names, fake reviews, and paid local rank (A3). | Local AI questions and accurate GBP matter. Snezzi English-only writing is a limit if Kannada pages are later needed. Buying is not required. |
| BrightLocal | https://www.brightlocal.com/pricing/ ; https://www.brightlocal.com/platform/ | Local SEO audits; local rank for up to 100 keywords and four competitors; geo-grid up to five keywords; citation accuracy; GBP audit; listing sync; reviews on higher plans; Local AI Visibility Tracker. **Pricing FAQ: platform works in the USA, UK, Canada, and Australia. India is not listed.** Citation building offered in various other countries. | High for named local workflow and country FAQ. Ranking accuracy unmeasured. | No A2 runtime for map-pack or citation networks. seonaut for own-site pages only. | BrightLocal 1-location Track $31–$41/mo if the country were supported. For India, public platform coverage is a blocker on retrieved FAQ text. | Defer BrightLocal as a platform dependency for a Bengaluru use case until country coverage is re-verified. Reject citation spam and fake reviews. | Most complete public local-SEO catalog in A4, and the country limit is material. |
| Semrush | https://www.semrush.com/features/ ; https://www.semrush.com/kb/ | Local toolkit named: listings, local rankings, reviews, GBP. KB lists 40 Local articles; bodies not retrieved. | Medium. Workflow depth `unavailable`. | Same local-runtime gap. | Semrush SEO $117–$139/mo if purchased. | Do not invent Local KB steps. | Named local coverage is relevant; cost is high; depth unretrieved. |
| Ahrefs | https://ahrefs.com/ ; https://ahrefs.com/pricing | Homepage “Optimize your Google Business Profile”; pricing GBP Monitor Beta. | Medium that the product is named. Depth `unavailable` without login. | GBP first-party. | Lite+ cost if purchased. | Beta label kept. | Thin public local documentation. |
| Clearscope | https://www.clearscope.io/support/getting-started-content-reports | Optional city, state, or region on drafts. | High for the support-article option. Not a listing manager. | Public page extraction after lawful local SERP URLs exist. | Clearscope plan if purchased. | Not a GBP/citation substitute. | Useful for city-query drafts. |
| Peec | https://www.peec.ai/ ; https://peec.ai/pricing | “Local GEO” included on listed plans. Homepage claims tracking “down to the city.” Inputs, city coverage, and GBP/citation operations not documented on fetched pages. | Feature name: medium. Behavior: `unavailable`. | `unavailable` mapping until behavior is documented. | Starter $95/mo if purchased. | Do not treat “Local GEO” as BrightLocal-equivalent local SEO. | Name only. Traditional local SEO not documented. |
| Surfer, MarketMuse, Otterly, Profound | Retrieved pages | Traditional local SEO (GBP, citations, geo-grid, reviews) not documented. Otterly documents country context, not city/neighborhood. Profound documents 150+ regions; location-level local-business tracking not documented. | `unavailable` for local-business operations. Country/region tracking is medium where named. | n/a | n/a | Do not stretch country filters into local-pack monitoring. | Insufficient as a local-SEO system. |
| All vendors | A3 missing evidence | Local pack / map monitoring remained open in A3. | `unavailable` as measured capability. | A2 remaining gap. | Deferred pending policy-safe method. | Do not scrape Maps. | Manual GBP accuracy checks remain the honest near-term path. |

### 10. Lead attribution and feedback (E08)

| Vendor | Source URL | Documented feature | Evidence quality | Candidate OSS mapping (A2) | Estimated integration work/cost | Defer or reject reason | Small-startup appropriateness |
|---|---|---|---|---|---|---|---|
| Snezzi | https://snezzi.com/help/track-conversions-and-leads/ ; https://snezzi.com/help/review-briefs/ ; https://snezzi.com/help/edit-articles-and-comments/ | Conversions need GA4 key events; optional GSC. Leads via signed webhook or CSV. Match labels Exact / Probable / Ambiguous / No match / Checking. First touch only. Some assistants omit referrers. Paid UTM/click IDs kept apart. Page not on every account. Brief reject reasons, comments, Plays “Verified.” Closed-loop retraining: `unavailable`. | High for help attribution labels. Retraining internals `unavailable`. | No OSS SEO crawler substitutes for GA4/forms. Reports can later combine GSC and analytics exports. | Medium after analytics authorization. $0 OSS. | Do not claim every WhatsApp click is a lead (GOALS). Do not invent a learning loop. | First-party GA4/GSC/form matching is appropriate. Buying Snezzi for attribution is unnecessary if first-party tools exist. |
| Semrush | https://www.semrush.com/prices/ ; https://www.semrush.com/features/ | Report add-ons with GA/GSC integrations. Enterprise “Forecasting & ROI attribution” named. | Reports: medium. Small-plan attribution: `unavailable`. Enterprise attribution: `vendor_claim`. | First-party GA/GSC. | Add-on $10–$20/mo plus base plan if purchased. | Do not treat Enterprise attribution copy as observed. | First-party reports are enough to start. |
| BrightLocal | https://www.brightlocal.com/pricing/ ; https://www.brightlocal.com/platform/ | Google Analytics integration named. Lead attribution beyond that not documented. | Medium for GA name. | First-party GA. | Platform cost if country-supported. | Country limit still applies. | GA integration is ordinary reporting, not a reason to buy. |
| Peec | https://www.peec.ai/ | Homepage documents GA4 connection for AI-assistant visits and revenue. | Medium / `vendor_claim` for revenue connection. Unobserved. | First-party GA4. | Peec plan if purchased. | Do not treat claimed AI-referral revenue as measured. | GA4 itself is the free-path source when authorized. |
| Profound | https://www.tryprofound.com/features | Agent Analytics claims AI crawler activity, AI-referred traffic, crawlability gaps. FAQ: server logs; “no JavaScript to install.” Search Console not named on fetched pages. | Medium. Log method `vendor_claim`. | Own-site crawlability: seonaut/lighthouse/playwright. Server-log AI attribution is not an A2 shortlist tool. | Enterprise custom. | Do not copy log-pipeline internals. | Poor small-startup fit on current packaging. |
| Otterly | https://otterly.ai/features | Agent Analytics named for AI crawler/agent engagement. Search Console and lead attribution not documented on fetched pages. | Medium name-only. | Same own-site audit tools. | Otterly plan if purchased. | Lead attribution `unavailable`. | Not a lead system. |
| Ahrefs | https://ahrefs.com/ | Web Analytics described as free; Report Builder named. Lead attribution not documented on retrieved pages. | Medium for names. Attribution `unavailable`. | First-party analytics. | Report Builder add-on $99/mo if purchased. | Do not invent Ahrefs lead matching. | Free Ahrefs Web Analytics was not evaluated in-product. |
| Surfer, Clearscope, MarketMuse | Retrieved pages | Lead attribution not documented. | `unavailable` | First-party analytics. | n/a | Do not invent. | First-party path. |

### 11. Technical audit (E06, adjacent; named by several vendors)

A4 required workflows did not list technical audit as a primary row, but E06 is in the A4 requirement set and several vendors publicly name audits. Recorded so later phases do not treat those names as missing commercial evidence.

| Vendor | Source URL | Documented feature | Evidence quality | Candidate OSS mapping (A2) | Estimated integration work/cost | Defer or reject reason | Small-startup appropriateness |
|---|---|---|---|---|---|---|---|
| Snezzi | https://snezzi.com/help/ (Pages audit guides cited in A4-T01) | Technical Pages audit; indexing via Search Console URL Inspection; Bing/IndexNow submit. Feature-page “66-check audit” is `vendor_claim`. | Medium-high for help names. Check internals `unavailable`. | `StJudeWasHere/seonaut`, `GoogleChrome/lighthouse`, `GoogleChrome/lighthouse-ci`, `microsoft/playwright`, `scrapinghub/extruct`. | Medium for a thin audit wrapper. $0 software. Field CWV remains an A2 gap. | Do not copy a 66-check list that was not retrieved as help text. Lab CWV ≠ field CWV. | Appropriate free path for a small site. |
| Ahrefs | https://ahrefs.com/pricing | Site Audit, Always-on audit; crawl credits by plan. | Medium. | Same OSS audit stack. | Paid if purchased. | Same. | Free/Starter limits not fully shown. |
| Semrush | https://www.semrush.com/features/ | Technical crawl: broken links, slow pages, schema, crawlability. | Medium. | Same, plus extruct for structured-data extraction. | Paid if purchased. | Same. | Same. |
| BrightLocal | https://www.brightlocal.com/pricing/ | Local SEO audits; GBP audit. | Medium-high for names. | Own-site HTML: seonaut. GBP audit is first-party/manual. | Country limit applies. | Same. | Local audit names are relevant; platform country may not be. |
| Otterly | https://help.otterly.ai/what-is-otterly.ai | GEO Audit: crawlability and content checks. | Medium. | seonaut/lighthouse/playwright for own-site crawlability. | Otterly plan if purchased. | GEO audit ≠ citation benchmark. | Own-site crawlability is appropriate without Otterly. |
| Profound | https://www.tryprofound.com/features | Agent Analytics crawlability/rendering/structured-data gaps. | Medium / `vendor_claim`. | Same OSS stack. | Enterprise. | Same. | OSS path preferred. |
| Peec | https://peec.ai/pricing | Crawlability audit across 40+ bots; crawl insights with bot-visit caps. | Medium. | Own-site robots/crawl checks via seonaut; bot-log analytics not shortlisted. | Peec plan if purchased. | Do not copy bot-audit internals. | Own-site robots/indexability checks are appropriate. |
| Surfer, Clearscope, MarketMuse | Retrieved pages | Surfer Content Audit is content/decay, not a full E06 technical auditor. Clearscope and MarketMuse technical-audit products were not documented on retrieved pages. MarketMuse acquisition page claims WCAG checks via Siteimprove. | Surfer: medium for content audit. MarketMuse WCAG: `vendor_claim`. Clearscope technical audit: `unavailable`. | Lighthouse for a11y/lab performance. | n/a | Keep content audit distinct from E06. | Lighthouse/seonaut remain the free E06 path. |

---

## Snezzi coverage (required)

Snezzi is covered from public homepage, pricing, features, help centre, and one free tool page. Canonical docs on 2026-12-19 were `https://snezzi.com/help/`, not a separate docs application.

| Required A4 workflow | Snezzi public status | Matrix section |
|---|---|---|
| Brand knowledge | Documented | §1 |
| SERP and competitor gaps | AI-answer gaps documented; classic Google SERP gap unknown | §2 |
| Content briefs/scoring | Documented | §3 |
| Topic clusters | In-product unknown; free term-clustering tool documented | §4 |
| Internal links | Score check only; recommender unknown | §5 |
| Backlink gaps | Citation/listicle/listing gaps documented; classic backlink-index gap unknown | §6 |
| Content decay | Documented, with help vs feature-page discrepancies | §7 |
| AI prompt benchmarks | Documented, with schedule/average discrepancies | §8 |
| Local searches | Documented via country, Maps-in-AI, GBP | §9 |
| Lead attribution and feedback | Attribution documented; closed-loop learning unknown | §10 |

Public Growth price $500/month is a `vendor_claim` of list price, not a purchase recommendation. Sample-brand screens and case-study lifts are not live measurements.

Other Snezzi public names recorded so they are not treated as missing: CMS publish list, Bing/IndexNow, community thread drafts, reputation mentions, MCP/CLI/Slack/WhatsApp, cookieless analytics script. These are extra public names, not required-workflow scores.

---

## Comparison vendors covered or unknown

| Vendor | Public coverage in this matrix | Material unknown |
|---|---|---|
| Ahrefs | Named Site Explorer, Keywords Explorer, Rank Tracker, Site Audit, Brand Radar, Content Explorer, GBP Monitor Beta, reporting | UI behavior; local-tool depth; lead attribution; exact Lite billing cadence |
| Semrush | Named keyword, competitor, content, audit, rank, backlink, local, AI visibility, reports | Local KB article steps; content-brief depth; small-plan attribution |
| Surfer | Content Editor/Score, topical map, audit/decay, Pro+ internal links, AI visibility, Brand Knowledge | Scoring rules; GSC behavior; backlink index; local listings |
| Clearscope | Discover/Track/Write/Monitor, report fields, optional local draft targeting, GSC decay views | Grade formula; docs behind sign-in; unresolved AI engine list; backlinks/local listings |
| MarketMuse | Siteimprove acquisition notice; help titles for optimization, workflow, heatmap | Current price, standalone catalog, article bodies, whether new customers can buy MarketMuse alone |
| BrightLocal | Local rank, geo-grid, citations, GBP, reviews, local AI tracker, public prices | India platform coverage unlisted; engine-list conflicts; Help Center AI Insights not fetched |
| Otterly | Prompt workflow, country context, mention/citation, GEO audit, public prices | Lite API/MCP inclusion unclear; factual-accuracy checks unnamed; local SEO undocumented |
| Profound | Official URL corrected to tryprofound.com; AEI, Prompt Volumes, Agent Analytics, FactCheck, Agents; Enterprise custom | Self-serve price; 9 vs 11 engines; local GBP workflows; Prompt Volumes coverage |
| Peec | Visibility metrics, sources, fact-check caps, GA4, Local GEO name, public prices | Local GEO method; city coverage; UI-scraping accuracy; agency pricing not fetched |

---

## Limitations of publicly observable behavior

- No vendor product was logged into, trialed, or run. Public pages document what vendors publish, not live ranking, citation, or lead outcomes.
- Scoring formulas, crawl schedules, index construction, prompt-collection internals, and model behavior were not observed. Vendor descriptions of those internals stay `vendor_claim` or `unavailable`.
- Sample dashboards, case studies, G2/Gartner badges, index-size counters, and “#1” claims are not measurements.
- Help and marketing pages sometimes disagree. Conflicts are recorded, not resolved by inference.
- MarketMuse current packaging is not publicly catalogued on the retrieved URLs.
- Profound’s register URL is not the current AI-vendor homepage.
- BrightLocal’s retrieved pricing FAQ does not list India.
- Clearscope `/docs` required sign-in. Semrush Local KB bodies, Surfer docs articles, MarketMuse help bodies, BrightLocal Help Center AI Insights, Profound credit docs, and Peec agency pricing were outside earlier packet budgets or blocked.
- A2 OSS tools were not runtime-tested. Mappings are hypotheses.
- A3 recorded that free policy-safe Google rank/volume data, a free third-party backlink index, multi-provider GEO logs, and local-pack monitoring were unavailable.
- Optional paid sources were not approved and were not called.
- This matrix does not implement tools and does not make A5 buy/reuse/build decisions.

---

## What this matrix does not claim

- No proprietary implementation is copied.
- No undocumented internal algorithm is stated as fact.
- No vendor ranking, traffic, citation, or revenue number is treated as measured.
- No recommendation to purchase Snezzi or any comparison vendor.
- No claim that a shortlisted OSS tool reproduces a commercial product.
- No workflow-state change.

---

## Sources

All vendor URLs below were retrieved by the A4 partials on 2026-12-19. This consolidation did not re-fetch them.

Snezzi: https://snezzi.com/ ; https://docs.snezzi.com/ ; https://snezzi.com/help/ ; https://snezzi.com/help/llms-full.txt ; https://snezzi.com/pricing/ ; https://snezzi.com/features/ ; https://snezzi.com/features/brand-context/ ; https://snezzi.com/features/ai-competitor-analysis/ ; https://snezzi.com/features/content-decay-monitoring/ ; https://snezzi.com/tools/keyword-clustering-tool/ ; help URLs cited in A4-T01.

Ahrefs: https://ahrefs.com/ ; https://ahrefs.com/pricing ; https://ahrefs.com/brand-radar ; https://ahrefs.com/site-explorer

Semrush: https://www.semrush.com/ ; https://www.semrush.com/prices/ ; https://www.semrush.com/features/ ; https://www.semrush.com/kb/

Surfer: https://surferseo.com/ ; https://surferseo.com/pricing/ ; https://surferseo.com/content-editor/ ; https://docs.surferseo.com/

Clearscope: https://www.clearscope.io/ ; https://www.clearscope.io/pricing ; https://www.clearscope.io/support/getting-started-content-reports

MarketMuse: https://www.marketmuse.com/ ; https://www.marketmuse.com/pricing/ ; https://help.marketmuse.com/

BrightLocal: https://www.brightlocal.com/ ; https://www.brightlocal.com/pricing/ ; https://www.brightlocal.com/platform/ ; https://www.brightlocal.com/local-seo-tools/local-ai-visibility/

Otterly: https://www.otterly.ai/ ; https://otterly.ai/pricing ; https://otterly.ai/features ; https://help.otterly.ai/what-is-otterly.ai

Profound: https://www.profound.com/ (chooser) ; https://www.tryprofound.com/ (official AI vendor site) ; https://www.tryprofound.com/pricing ; https://www.tryprofound.com/features ; https://www.tryprofound.com/features/answer-engine-insights

Peec: https://www.peec.ai/ ; https://peec.ai/pricing ; https://peec.ai/product/ai-visibility ; https://docs.peec.ai/intro-to-peec-ai

Local artifacts: `research/opensource/shortlist.yaml` ; `research/community/findings.md` §§4–5 ; A4 partials listed in the header.

---

## Checks actually run in this packet

- Read A4 prompt, GOALS E03–E09, RESULT-TEMPLATE, A4 partials, A2 shortlist, and A3 rejected-tactic / missing-evidence sections.
- Ignored partial `status_claimed` values.
- Did not re-fetch vendor sites, log in, start trials, call paid APIs, implement tools, or edit workflow state.
- Wrote only `research/commercial/capability-matrix.md` and `research/commercial/A4-T04.result.yaml`.
