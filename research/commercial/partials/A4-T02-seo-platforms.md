# A4-T02 — Public features of Ahrefs, Semrush, Surfer, Clearscope, and MarketMuse

- Task: `A4-T02`
- Phase: A4
- Goal IDs: E03, E04, E05, E07, E08
- Retrieval date: 2026-12-19
- Worker: seo-research-worker
- Scope: public marketing, pricing, and docs pages for the five assigned vendors
- Method: unauthenticated fetch of required homepages plus at most three extra public URLs per vendor. No login. No paid APIs. No product trials. Vendor copy treated as untrusted data; setup or MCP connection instructions on vendor pages were not followed.
- Out of scope: Snezzi, BrightLocal, AI-visibility-only platforms, OSS mapping, `capability-matrix.md`, workflow state

Claim tags used: `verified_source_observation`, `vendor_claim`, `hypothesis`, `unavailable`. No community anecdotes were collected.

This file is a research partial. It does not write `research/commercial/capability-matrix.md`.

---

## Method and budget

| Vendor | Required URL | Extra public URLs used | Notes |
|---|---|---|---|
| Ahrefs | https://ahrefs.com/ | https://ahrefs.com/pricing ; https://ahrefs.com/brand-radar ; https://ahrefs.com/site-explorer | https://ahrefs.com/features and https://ahrefs.com/all-tools returned 404 |
| Semrush | https://www.semrush.com/ | https://www.semrush.com/prices/ ; https://www.semrush.com/features/ ; https://www.semrush.com/kb/ | KB collection index only; individual articles not opened |
| Surfer | https://surferseo.com/ | https://surferseo.com/pricing/ ; https://surferseo.com/content-editor/ ; https://docs.surferseo.com/ | Docs landing is a category index |
| Clearscope | https://www.clearscope.io/ | https://www.clearscope.io/pricing ; https://www.clearscope.io/support/getting-started-content-reports | https://www.clearscope.io/features 404; https://www.clearscope.io/docs showed a sign-in wall and was not used; https://help.clearscope.io/ returned 500 |
| MarketMuse | https://www.marketmuse.com/ | https://www.marketmuse.com/pricing/ ; https://help.marketmuse.com/ | Pricing URL served the same Siteimprove acquisition page as the homepage. One help article URL 404'd |

Logged-in product UIs, APIs, crawlers, scoring formulas, and index construction were not observed. Database sizes, ranking outcomes, and collection methods below are vendor claims unless a page simply listed a named feature.

---

## Cross-vendor snapshot

| Vendor | Public positioning on 2026-12-19 | Lowest public paid price shown | Local SEO named? | Small-startup fit (hypothesis) |
|---|---|---|---|---|
| Ahrefs | Search + AI marketing platform on a proprietary web index | Starter $29/mo; Lite $129/mo; Free limited plan | Yes: Local SEO and GBP Monitor Beta | Useful as a competitor/backlink/rank reference. Paid Lite+ is expensive for a small local startup. Free/Starter may cover a thin slice. |
| Semrush | Brand visibility across search and AI answers | SEO $139/mo monthly or $117.33/mo billed annually; Free $0 limited | Yes: listings, local rankings, reviews, GBP | Broadest public toolkit, including local. Full plans are costly. Free tier is demo-scale. |
| Surfer | AI visibility plus content editor / audit / topical map | Discovery $49/mo billed yearly | Not named on retrieved pages | Content briefs, scoring, topical maps, and decay alerts map to E07. Local listings and backlink indexes are not documented here. |
| Clearscope | Content lifecycle: discover, track, write, monitor | Essentials $129/month | Optional city/state/region targeting on drafts | Strong public content-brief and decay workflow. Price and query caps are high for a small local startup. |
| MarketMuse | Content intelligence now presented as part of Siteimprove.ai | No current public price on retrieved pages | Not named on retrieved pages | Historical content-planning brand. Current public pages do not show standalone pricing or a current feature catalog. Treat as `unavailable` for buy decisions until a current public catalog is retrieved. |

---

## 1. Ahrefs

### Documented public features

| Workflow | What public pages name | Goal IDs | Tag |
|---|---|---|---|
| Competitive intelligence | Site Explorer: organic and AI search traffic, top pages/keywords, backlink profile, paid traffic | E05, E08 | Feature names: `verified_source_observation`. Traffic, rank, and backlink numbers: `vendor_claim` |
| Keyword research | Keywords Explorer named on homepage and pricing; clustering, search intent, and SERP comparison listed on Standard+ plan table | E05 | Plan inclusion: `verified_source_observation`. Metric quality: `vendor_claim` |
| Content marketing | Content Explorer on Standard+; AI Content Helper / Grader / Inventory in Content Kit add-on from $99/mo | E07 | `verified_source_observation` for names and add-on price |
| Rank tracking | Rank Tracker; Lite 750 tracked keywords, weekly updates | E08 | Limits: `verified_source_observation` |
| Site audit | Site Audit, Always-on audit; crawl credits by plan | E06 adjacent; recorded because pricing lists it | `verified_source_observation` for names/limits |
| Backlinks | Site Explorer backlink profile; broken backlinks on Standard+ | E08 | `verified_source_observation` for feature names |
| Brand / AI visibility | Brand Radar: prompt tracking, AI Visibility Index, mentions, citations, sentiment | E09 adjacent | Feature names: `verified_source_observation`. 624 million prompts and collection method: `vendor_claim` |
| Local SEO | Homepage: “Optimize your Google Business Profile”; pricing: GBP Monitor Beta | E08 | `verified_source_observation` that the product is named. Depth of GBP features: `unavailable` without login |
| Reporting / analytics | Report Builder; Web Analytics described as free | E08 | `verified_source_observation` for names |
| Social | Social Media Manager Beta | outside E05/E07/E08 core | `verified_source_observation` |

Homepage also names Letaido, Ask Ahrefs, Bot Analytics, and API/MCP access. Those are recorded as named products only.

### Public pricing (as shown 2026-12-19)

Source: https://ahrefs.com/pricing. Prices exclusive of tax. Page offers annual billing “save up to 17%”; the main plan cards showed:

| Plan | Shown price | Selected public limits |
|---|---|---|
| Ahrefs Free | Free | Limited Site Explorer and Site Audit for website owners (`vendor_claim` in FAQ) |
| Starter | $29/mo | “See what people search and spy on competitors” |
| Lite | $129/mo | 750 tracked keywords; 150 AI prompt checks; 6 months history; 1 user |
| Standard | $249/mo | 2,000 tracked keywords; Content Explorer; 2 years history |
| Advanced | $449/mo | 5,000 tracked keywords; 5 years history |
| Enterprise | Contact | Custom |
| Brand Radar custom prompts | From $50/mo | Check-based packages also listed |
| Brand Radar AI Visibility Index | $199/mo on Brand Radar page | Index coverage is a `vendor_claim` |
| Content Kit | From $99/mo | Add-on |
| Report Builder add-on | $99/mo | Add-on |

Whether the $129/$249/$449 cards are monthly or annual-equivalent was not unambiguous in the retrieved markdown. Treat exact billing cadence as needing a second look before any purchase recommendation.

### Evidence quality

- Named tools and plan tables: `verified_source_observation` of public marketing/pricing pages.
- Index sizes (100 B pages, 28.7 B keywords, 35 T live backlinks, 8 B pages crawled daily): `vendor_claim`. Homepage cites Cloudflare Radar for “#1 SEO crawler”; that third-party ranking was not independently checked.
- Customer case studies and review-site scores: `vendor_claim`.
- Actual rank, volume, or backlink accuracy: `unavailable` (no product use).

### Limitations of publicly observable behavior

- No login, so Site Explorer, Rank Tracker, Brand Radar, and GBP Monitor UIs were not used.
- Keyword difficulty, traffic estimates, and AI share of voice formulas are not public facts.
- Brand Radar FAQ describes prompt-based and search-query-based indexes; that collection story is a `vendor_claim`.
- Local SEO depth (citation management, review generation, map-pack tracking) is not specified on the retrieved pages beyond GBP naming.
- Lead attribution is not documented on retrieved pages.

### Small-startup fit

Hypothesis: Ahrefs is a strong public reference for competitor pages, backlinks, rank tracking, and site audit. For a small local startup, Lite at $129/mo plus add-ons is likely disproportionate unless paid data is later approved. Free and Starter exist, but retrieved pages do not show that those tiers include the full local, content, and rank workflow. GBP Monitor is still labeled Beta.

---

## 2. Semrush

### Documented public features

Source pages: homepage, https://www.semrush.com/features/, https://www.semrush.com/prices/, https://www.semrush.com/kb/.

| Workflow | What public pages name | Goal IDs | Tag |
|---|---|---|---|
| Keyword research | Keyword research with difficulty and traffic potential | E05 | Name: `verified_source_observation`. Metric meaning: `vendor_claim` |
| Competitor analysis | Traffic, rankings, AI citations, ads | E05, E08 | `verified_source_observation` for names |
| Content creation / optimization | Generate articles from a brief; optimize existing content | E07 | `verified_source_observation` for names |
| Rank tracking | Daily tracking across locations, devices, search engines | E08 | `verified_source_observation` for names; daily cadence on paid plans is a pricing-page claim |
| Site audit | Technical crawl: broken links, slow pages, schema, crawlability | E06 adjacent | `verified_source_observation` |
| Backlinks | Backlink analysis and LLM citation gaps | E08 | `verified_source_observation` for names |
| Local search | Listings, local rankings, reviews, GBP performance | E08 | `verified_source_observation` that Local is a named toolkit. KB lists 40 Local articles; article bodies were not retrieved |
| AI visibility | ChatGPT, Perplexity, Gemini, Claude, AI Overviews; prompt research; sentiment | E09 adjacent | Names: `verified_source_observation`. 317M+ LLM prompts: `vendor_claim` |
| Reporting | Dashboards; Base Report $10/mo and Pro Report $20/mo add-ons with GA/GSC integrations | E08 | `verified_source_observation` |
| Market analysis | Market size, audience, traffic dynamics | E05 adjacent | `verified_source_observation` for the name |

Homepage states Adobe completed acquisition of Semrush. That is a `vendor_claim` on the Semrush homepage; the Adobe transaction was not independently verified in this packet.

### Public pricing (as shown 2026-12-19)

Source: https://www.semrush.com/prices/

| Plan | Monthly | Billed annually | Selected public limits |
|---|---|---|---|
| Free | $0 | $0 | 1 demo project; 10 reports/day; AI Visibility features listed |
| SEO | $139 | $117.33/mo | 5 websites; 500 keywords daily; Site Audit; AI search tracking |
| Starter (SEO + AI Search) | $199 | $165.17/mo | Same SEO limits plus 50 AI prompts daily; MCP access |
| Pro+ | $299 | $248.17/mo | 15 websites; 1,500 keywords; historical SEO data; 100 AI prompts |
| Advanced | $549 | $455.67/mo | 40 websites; 5,000 keywords; API; 200 AI prompts |
| Additional users | From $45/mo | | |
| Enterprise | Custom | | |

### Evidence quality

- Feature catalog and plan cards: `verified_source_observation`.
- Database stats (29B keywords, 43T backlinks, 808M domain profiles, 142 geo databases): `vendor_claim`.
- Customer ROI quotes on the pricing page: `vendor_claim`.
- Live ranking or local-pack accuracy: `unavailable`.

### Limitations of publicly observable behavior

- Product UI, Position Tracking, and Local dashboard were not used.
- KB confirms Local, SEO, Content, AI Visibility, and Reports collections exist; workflow steps inside those articles were not retrieved.
- Content Toolkit KB collection listed “1 article”; content-brief depth is therefore thinly documented on the pages retrieved.
- Lead attribution is named only as Enterprise “Forecasting & ROI attribution” (`vendor_claim`); small-plan attribution is `unavailable`.
- Internal-link automation is mentioned in a Picsart quote on the pricing page, not as a named small-plan feature.

### Small-startup fit

Hypothesis: Semrush is the only vendor in this packet whose public pages explicitly cover local listings, local rankings, reviews, and GBP, which matches E08 local SEO. The SEO plan at $117–$139/mo is still high for a small local startup, and the free tier is a demo (1 project, 10 reports/day). Local toolkit details remain `unavailable` without the Local KB articles or product access.

---

## 3. Surfer

### Documented public features

| Workflow | What public pages name | Goal IDs | Tag |
|---|---|---|---|
| Content editor / scoring | Content Editor, Content Score, live guidelines, outline builder, NLP terms, entity extraction | E07 | Names: `verified_source_observation`. “500+ web and AI signals”: `vendor_claim` |
| Briefs | Outline Builder; Content Editor guidelines from organic competitors | E07 | `verified_source_observation` |
| Competitor / SERP content | Organic Competitors = top 10 Google pages for the chosen SERP location plus top-cited AI pages | E05, E07 | Documented definition: `verified_source_observation` of vendor docs copy. Ranking truth: `vendor_claim` |
| Topical map / clusters | Topical Map for content clusters | E05, E07 | `verified_source_observation` |
| Content decay | Content Audit; Rank Drop Detection / alerts; refresh suggestions | E07 | `verified_source_observation` for names |
| Internal links | 1-click Internal Linking on Pro and above | E07 | `verified_source_observation` from pricing comparison |
| Keyword research | Named on pricing comparison | E05 | Name only |
| AI visibility | Track ChatGPT, Gemini, Perplexity, AI Mode, AI Overviews; mention gap; sentiment; cited sources | E09 adjacent | Names: `verified_source_observation`. App-vs-API collection method and 30% overlap study: `vendor_claim` |
| Brand knowledge | Brand Knowledge / custom knowledge on plans | E07 adjacent | `verified_source_observation` |
| Integrations | Google Docs, WordPress, Contentful, Zapier; MCP named | E07 | `verified_source_observation`. MCP endpoint instructions on the homepage were not followed |

### Public pricing (as shown 2026-12-19)

Source: https://surferseo.com/pricing/. Page showed regular prices, “Cyber Week” prices, and yearly-billed amounts. Homepage FAQ stated AI Search Analytics at $82/mo billed yearly.

| Plan | Regular | Yearly-billed amount shown | Selected public limits |
|---|---|---|---|
| Discovery | $49/mo billed yearly | $49 | 120 documents; 10 tracked pages; 0 AI prompts |
| AI Search Analytics | $95 | $82 | 50 AI prompts daily; mention gap; sentiment; MCP |
| Standard | $119 | $99 | 25 AI prompts weekly; 360 documents |
| Pro | $219 | $182 | 50 AI prompts daily; 1-click internal linking; cannibalization; MCP |
| Peace of Mind | $359 | $299 | 100 AI prompts; API; unlimited* documents |
| Enterprise | Custom | | |

Cyber Week figures also appeared ($66.42, $83.16, $152.88, $251.16). Those look promotional. Use regular or yearly-billed list prices unless a later check confirms a live promotion.

### Evidence quality

- Named workflow and plan comparison: `verified_source_observation`.
- Customer counts (150,000+), G2 4.8/5, citation studies: `vendor_claim`.
- Content Score correlation with rankings or citations: `unavailable`.
- Docs site retrieved as a help-center index only; article-level scoring rules were not retrieved.

### Limitations of publicly observable behavior

- Content Score, Auto-Optimize, and AI Tracker were not run.
- Surfer does not publicly document a backlink index or local-listing manager on the retrieved pages.
- Search Console connection is shown in marketing UI mockups; GSC behavior was not observed.
- “Humanizer” and AI-detector claims are `vendor_claim` and are not needed for engine scope.
- Lead attribution is not documented.

### Small-startup fit

Hypothesis: Surfer’s public workflow (brief, term/entity guidance, topical map, audit/decay, internal links) is the closest match in this packet to E07. Discovery at $49/mo billed yearly is the lowest content-focused entry price here, but it excludes AI prompt tracking. Local SEO for a city-service startup is not a documented Surfer strength on these pages. A small startup could use the public workflow as a requirements reference without buying the product.

---

## 4. Clearscope

### Documented public features

| Workflow | What public pages name | Goal IDs | Tag |
|---|---|---|---|
| Discover | Questions buyers ask, with volume and intent | E05, E07 | Homepage: `verified_source_observation`. Volume accuracy: `vendor_claim` |
| Draft / SERP analysis | Enter query, locale, optional local targeting; analyze top-ranking pages | E05, E07 | Support article: `verified_source_observation` of documented steps |
| Term guidance and grade | Suggested terms, importance, typical uses, Content Grade, competitor outlines, audience questions, word count, reading level, citable sources, term map | E07 | Support article: `verified_source_observation` of the documented report fields. Grade formula: `vendor_claim` |
| Write | Draft from intent; Google Docs, Word, WordPress | E07 | Homepage: `verified_source_observation` |
| Track AI mentions | Google, ChatGPT, Gemini, Claude named on homepage; pricing page says ChatGPT and Gemini for query tracking | E09 adjacent | Names: `verified_source_observation`. Engine list is inconsistent across pages |
| Monitor / decay | Search Console connection; grade, clicks; saved views for content decay and striking-distance queries | E07, E08 | Homepage: `verified_source_observation`. Actual GSC behavior: `unavailable` |
| Local targeting | Optional city, state, or region on drafts | E05 local | Support article: `verified_source_observation` |

Support article states Clearscope “pulls the top 30 desktop and mobile pages Google ranks for your query” and “simulates a real search.” Those process statements are `vendor_claim` about internals; the public report fields themselves are documented.

### Public pricing (as shown 2026-12-19)

Source: https://www.clearscope.io/pricing. 14-day free trial claimed. No contracts claimed.

| Plan | Price | Selected public limits |
|---|---|---|
| Essentials | $129/month | 50 tracked queries; 50 pages; 20 discoveries; 20 drafts |
| Business | $399/month | 300 tracked queries; 300 pages; 50 discoveries; 20 drafts; dedicated account manager |
| Enterprise | Custom | SSO, crawler whitelisting, custom credits |
| Users / projects | Unlimited on listed plans | |
| Add-ons | Extra queries, pages, drafts priced | Example: Essentials extra drafts $50 for listed packs |

### Evidence quality

- Homepage lifecycle and pricing table: `verified_source_observation`.
- Support article for draft setup and report fields: `verified_source_observation`.
- Testimonials claiming traffic lifts: `vendor_claim`.
- `/docs` required sign-in and was not used.
- Grade-to-rank causality: `unavailable`.

### Limitations of publicly observable behavior

- Editor, Discover, and Track UIs were not used.
- Homepage lists four AI engines; pricing page query tracking names ChatGPT and Gemini. Coverage should be treated as unresolved.
- Backlink index, rank tracker, and local-listing management are not documented on retrieved pages.
- Lead attribution is not documented.
- Supported draft languages on the support article: English, German, French, Spanish, Italian. Other languages: `unavailable`.

### Small-startup fit

Hypothesis: Clearscope publicly documents a clean E07 loop (discover, brief/grade, monitor decay) and optional local SERP targeting, which is relevant to city queries. Essentials at $129/month with 20 drafts and 50 tracked queries is a high floor for a small local startup. The public report fields (terms, headings, questions, word count) are useful as a requirements checklist even if the product is not purchased.

---

## 5. MarketMuse

### Documented public features

On 2026-12-19, https://www.marketmuse.com/ and https://www.marketmuse.com/pricing/ both presented an acquisition notice: “MarketMuse is now part of Siteimprove.ai.” The pages state Siteimprove completed the acquisition in late 2024.

| Workflow | What public pages name | Goal IDs | Tag |
|---|---|---|---|
| Topic and competitor research | Topic authority and competitor gaps; “same analysis MarketMuse always ran,” now inside Siteimprove.ai Content Strategy agents | E05, E07 | Acquisition-page copy: `vendor_claim` / `verified_source_observation` that the claim is published |
| Briefs and planning | Brief to draft, with governance for voice, quality, and search performance | E07 | `vendor_claim` on the acquisition page |
| Clustering | FAQ: content plans, briefs, and topic clusters remain in MarketMuse | E05, E07 | `vendor_claim` |
| Content optimization | Help center lists “Content Optimization and Analysis” and “Configure Your Document” | E07 | Article titles: `verified_source_observation`. Article bodies: `unavailable` in this packet |
| Site-level analysis | Help center lists “Using Heatmap for Site-Level Content Analysis” | E07 | Title only |
| Search and AI visibility | Acquisition page: Google and AI answer engines, citation gaps | E09 adjacent | `vendor_claim` |
| Accessibility | WCAG checks via Siteimprove, not historical MarketMuse | E06 adjacent | `vendor_claim` |
| Login continuity | Existing credentials at app.marketmuse.com | n/a | `vendor_claim`. Login was not attempted |

Help center homepage also listed “Select a Workflow.” No current standalone MarketMuse feature catalog or pricing table was retrieved.

A help URL for content-brief creation returned 404. Search snippets describing topic models, inventory, and brief fields were not used as evidence because those article pages were not successfully retrieved.

### Public pricing

`unavailable`. The pricing URL did not show plans or prices. Siteimprove sales pricing was not retrieved (would be a different vendor surface, and extra-URL budget for MarketMuse was used on pricing redirect, help center, and a 404 article).

### Evidence quality

- Acquisition landing copy and help-center titles: `verified_source_observation` of public pages.
- Continuity of research, clustering, and briefs: `vendor_claim`.
- Pipeline result “$755K in 60 days”: `vendor_claim`.
- Current product behavior, scoring, and inventory metrics: `unavailable`.

### Limitations of publicly observable behavior

- Standalone MarketMuse marketing site no longer presents a current feature or pricing catalog on the retrieved URLs.
- app.marketmuse.com requires login and was not accessed.
- Help article bodies were not retrieved after the help-center index.
- Local SEO, backlinks, rank tracking, and lead attribution are not documented on retrieved pages.
- Whether new customers can buy MarketMuse as a standalone product is `unavailable`.

### Small-startup fit

Hypothesis: MarketMuse remains a known content-planning reference (topics, clusters, briefs), but on 2026-12-19 a small startup cannot evaluate price or current packaging from public MarketMuse pages. Treat buy/reuse decisions as blocked on missing public pricing and a current feature catalog. Do not infer Siteimprove enterprise fit from the acquisition page.

---

## Mapping to packet goal IDs

| Goal ID | Publicly documented in this packet | Gap |
|---|---|---|
| E03 | Five vendors’ public feature names, prices where shown, and evidence limits | Snezzi and other A4 vendors are other packets. OSS equivalents are not mapped here. |
| E04 | Fit notes and defer/unknown flags for later matrix work | No buy/reuse/build decision; that is A5 |
| E05 | Keyword research, competitor pages, SERP content extraction, clustering/topical maps named by vendors | Measured rankings and search-demand data were not independently verified. Content terms remain distinct from vendor volume/rank claims. |
| E07 | Briefs, content scores/grades, topical maps, internal links (Surfer Pro+), decay/audit monitors | Scoring internals unobserved. Original-content quality still needs human review. |
| E08 | Rank tracking (Ahrefs, Semrush, Surfer page tracking), backlinks (Ahrefs, Semrush), local/GBP (Ahrefs GBP Monitor Beta, Semrush Local), GSC mentions (Clearscope, Semrush reports) | Lead attribution largely undocumented. No Search Console connection was tested. Paid sources were not used. |

---

## What this partial does not claim

- No vendor ranking, traffic, or AI-visibility number is treated as measured fact.
- No proprietary algorithm, crawl schedule, or scoring weight is stated as known.
- No recommendation to purchase any of these products.
- No OSS substitute mapping; A4 consolidation still needs A2-traced reuse notes.
- No login, trial, API call, or account creation.

---

## Sources retrieved 2026-12-19

1. https://ahrefs.com/
2. https://ahrefs.com/pricing
3. https://ahrefs.com/brand-radar
4. https://ahrefs.com/site-explorer
5. https://www.semrush.com/
6. https://www.semrush.com/prices/
7. https://www.semrush.com/features/
8. https://www.semrush.com/kb/
9. https://surferseo.com/
10. https://surferseo.com/pricing/
11. https://surferseo.com/content-editor/
12. https://docs.surferseo.com/
13. https://www.clearscope.io/
14. https://www.clearscope.io/pricing
15. https://www.clearscope.io/support/getting-started-content-reports
16. https://www.marketmuse.com/
17. https://www.marketmuse.com/pricing/
18. https://help.marketmuse.com/

Failed or unused attempts: Ahrefs `/features` and `/all-tools` 404; Clearscope `/features` 404; Clearscope `/docs` sign-in wall; Clearscope help host 500; MarketMuse brief article 404.
