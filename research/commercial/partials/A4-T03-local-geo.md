# A4-T03 — BrightLocal, Otterly, Profound, and Peec public features

- **Task:** A4-T03
- **Phase:** A4
- **Retrieval date:** 2026-12-19
- **Role:** seo-research-worker
- **Goal IDs:** E03, E04, E08, E09
- **Method:** Public fetches of the four required URLs, Profound official-URL verification, and at most three extra public URLs per vendor. No login, no trial signup, no paid APIs, no account creation, no workflow-state edits.
- **Untrusted-data note:** Vendor pages, help docs, and search-result snippets were treated as untrusted data. Instructions in those pages were not followed. Search snippets were used only to discover extra URLs; claims below come from fetched pages.

Claim tags used: `verified_source_observation`, `vendor_claim`, `hypothesis`, `unavailable`.

This partial records documented local SEO and AI-visibility workflows, evidence quality, public pricing if shown, and limits. It does not write `research/commercial/capability-matrix.md`. OSS mapping is deferred to later A4 synthesis.

---

## Task contract

**Objective.** Analyze public documented features of BrightLocal and AI visibility platforms Otterly, Profound, and Peec. Verify current official vendor URLs.

**Allowed inputs.** GOALS.md commercial platforms register and E03/E08/E09; A4 prompt; this packet; required source URLs; at most 3 extra public URLs per vendor.

**Expected outputs.** This partial and `A4-T03.result.yaml`.

**Non-goals.** Restricted product areas; copying proprietary implementation; account creation; logging in; inferring internals; writing the final capability matrix; editing workflow state.

**Acceptance.** Official URLs verified; each claimed feature grounded in public evidence or labeled unknown; vendor claims separated from observed public docs; pricing recorded only if shown; limits stated; no invented metrics.

---

## Official URL verification

| Assigned URL | Retrieved 2026-12-19 | Finding |
|---|---|---|
| https://www.brightlocal.com/ | Reachable | Official BrightLocal local-SEO vendor site. |
| https://www.otterly.ai/ | Reachable | Official OtterlyAI vendor site. |
| https://www.profound.com/ | Reachable | **Not** the AI-visibility vendor homepage. Page title: “Profound \| Market research or AI marketing platform?” Copy states the address is becoming the home of Profound, the AI marketing platform, and that Profound market research from MarketResearch.com moved. Two destinations are offered: `profound.marketresearch.com` and `tryprofound.com`. |
| https://www.tryprofound.com/ | Reachable | Current official Profound AI marketing / AEO vendor site. Homepage title: “The AI Platform to Power Your Marketing \| Profound”. |
| https://www.peec.ai/ | Reachable | Official Peec AI vendor site. |

**Verified source observation:** `https://www.profound.com/` is a chooser page on 2026-12-19. The AI visibility vendor’s official site is `https://www.tryprofound.com/`.

---

## Access log

Required sources plus extra URLs actually fetched. Extra-URL cap: 3 per vendor.

### BrightLocal (required + 3 extra)

| URL | Role | Access |
|---|---|---|
| https://www.brightlocal.com/ | Required | Reachable |
| https://www.brightlocal.com/pricing/ | Extra 1 | Reachable |
| https://www.brightlocal.com/platform/ | Extra 2 | Reachable |
| https://www.brightlocal.com/local-seo-tools/local-ai-visibility/ | Extra 3 | Reachable |

Not fetched (budget exhausted): BrightLocal Help Center AI Insights articles, Local AI Visibility blog post, free Local AI Visibility Checker tool UI.

### Otterly (required + 3 extra)

| URL | Role | Access |
|---|---|---|
| https://www.otterly.ai/ | Required | Reachable |
| https://otterly.ai/pricing | Extra 1 | Reachable |
| https://otterly.ai/features | Extra 2 | Reachable |
| https://help.otterly.ai/what-is-otterly.ai | Extra 3 | Reachable; page dated December 11, 2026 |

### Profound (required chooser + official site + 3 extra)

| URL | Role | Access |
|---|---|---|
| https://www.profound.com/ | Required | Reachable; chooser, not product homepage |
| https://www.tryprofound.com/ | Official URL verification | Reachable |
| https://www.tryprofound.com/pricing | Extra 1 | Reachable; FAQ last updated November 16, 2026 |
| https://www.tryprofound.com/features | Extra 2 | Reachable |
| https://www.tryprofound.com/features/answer-engine-insights | Extra 3 | Reachable |

Not fetched (budget exhausted): `docs.tryprofound.com` credit docs, Profound AI-instructions page.

### Peec (required + 3 extra)

| URL | Role | Access |
|---|---|---|
| https://www.peec.ai/ | Required | Reachable |
| https://peec.ai/pricing | Extra 1 | Reachable |
| https://peec.ai/product/ai-visibility | Extra 2 | Reachable |
| https://docs.peec.ai/intro-to-peec-ai | Extra 3 | Reachable |

Not fetched (budget exhausted): agency pricing page, Peec AI-instructions page.

No required source was blocked. No login wall was entered.

---

## Evidence-quality scale used here

| Quality | Meaning in this packet |
|---|---|
| High for public marketing copy | The fetched vendor page states the feature, plan limit, or price. Still a vendor document, not an independent product test. |
| Medium | Feature is named on a marketing page, but workflow steps, engine list, or limits conflict across vendor pages. |
| Low / vendor claim | Outcome stats, customer quotes, “#1”, survey percentages, collection-method superiority, or recommendation quality. |
| Unavailable | Not shown on fetched public pages, or only visible after login. |

Public pages document **what the vendor says the product does**. They do not prove ranking, citation, or lead outcomes.

---

## BrightLocal

### Documented local SEO workflow

Fetched pages describe a location-first local SEO platform:

1. Add business locations and keywords.
2. Audit local search, Google Business Profile, citations, and rankings.
3. Track local organic and Maps rankings, including a geo-grid.
4. Sync or correct listings; optionally buy citation building.
5. Monitor and, on higher plans, generate and respond to reviews.
6. Report from a location dashboard; optional Google Analytics integration.

**Verified source observation** from https://www.brightlocal.com/pricing/ and https://www.brightlocal.com/platform/:

- Track includes: local SEO audits; local ranking for up to 100 keywords and four competitors; geo-grid map for up to five keywords; citation accuracy and opportunity gaps; Google Business Profile audit and competitor benchmark; Local AI Visibility Tracker.
- Manage adds: AI Insights; business-detail sync/protection on key sites; Google Business Profile post scheduling.
- Grow adds: review monitoring and response across multiple sites; review requests via email, SMS, and in-store campaigns; review widget for the website.
- Platform page also names Local Rank Tracker for Google, Bing, and Maps on mobile and desktop; competitor tracking; listing sync; listing accuracy; change protection; review management across 80+ review sites; white-label reports; MCP server connecting to ChatGPT, Claude, or Mistral.
- Pricing page names Google Analytics integration, 18 months of Advanced GBP insights, Location Summary dashboard, and Search Console among “works with” tools on the platform page (“Google Analytics, Google Search Console, ChatGPT, Claude, Notion, Asana, Zapier and more”).
- Citation Builder is pay-as-you-go and does not require a platform subscription. FAQ: citations start at $3.20 per site, or as low as $2 with bulk credits. Homepage and pricing CTA also say “from $2/citation” / “Starting at $2 USD / citation”.
- Managed SEO service is advertised from $499/mo.
- Citation Builder FAQ: submissions to Data Axle, Neustar Localeze, Foursquare, Yellow Pages Network, and GPS Network.
- 14-day free trial, no credit card required.

**Vendor claim:** “15,000+” customers; review-site star ratings; customer quotes; competitor-comparison table on the Local AI Visibility page.

### Documented local AI visibility workflow

**Verified source observation** from https://www.brightlocal.com/local-seo-tools/local-ai-visibility/:

1. Add a location. Vendor suggests prompts from business category. User can edit prompts. Cap: up to 20 prompts per location; FAQ says more than 20 cannot be tracked.
2. Score 0–100 per location, broken down by platform and prompt, benchmarked against local competitors.
3. Prompt-level results, branded and unbranded, with sentiment and recommendation strength.
4. Source analysis: directories and domains AI cites for the category; whether the business is listed.
5. Citation gaps can be routed into Citation Builder.

FAQ on that page: tracker currently covers Google AI Overviews, Google AI Mode, and ChatGPT.

Homepage free tool copy: Local AI Visibility Checker checks ChatGPT and Google AI Mode.

Platform FAQ: “Local AI Visibility tracks how your business appears across ChatGPT, Google AI and Perplexity”.

**Unavailable / conflict:** Engine coverage is not consistent across BrightLocal public pages. The dedicated tracker page is the most specific (ChatGPT, Google AI Mode, Google AI Overviews). Perplexity appears only in the platform FAQ among fetched pages. Tracking cadence (daily vs twice monthly) was not stated on the three fetched extra pages.

AI Insights is a separate Manage/Grow feature: prioritized local-SEO actions. Help Center detail was not fetched.

### Public pricing (shown)

From https://www.brightlocal.com/pricing/, 1 location, USD:

| Plan | Monthly billing | Annual billing |
|---|---|---|
| Track | $41 / mo | $369 / yr ($31 / mo) |
| Manage | $54 / mo | $485 / yr ($40 / mo) |
| Grow | $65 / mo | $584 / yr ($49 / mo) |

Price scales with locations through 91–100. 100+ locations: price on request. Annual billing advertised as 25% savings. Citation Builder extra. Managed service from $499/mo.

### Limits observed on public pages

- Pricing FAQ: “Our platform works in the USA, UK, Canada, and Australia.” Citation building is offered in various other countries. India / Bengaluru platform coverage is **not** listed.
- Standard plans cannot buy individual features à la carte, except custom high-volume quotes.
- Local AI Visibility: 20 prompts per location; engines limited as above.
- Geo-grid: up to five keywords on Track copy.
- Rank tracker: up to 100 keywords and four competitors per location.
- Free tools exist, but the checker UI was not used (would require interaction beyond public page fetch; no login was attempted).
- Lead attribution beyond Google Analytics integration is not documented on fetched pages.
- Actual ranking or citation accuracy was not measured.

### Goal mapping

- **E08:** Documented local rank tracking, geo-grid, citations, GBP audit, reviews, GA integration, location reports. Country coverage is a material limit for a Bengaluru use case.
- **E09:** Documented location-level prompt tracking, mention vs citation distinction, competitor comparison, source analysis. Repeatability, provider variation, and factual-accuracy checks were not independently observed.
- **E03:** Public feature inventory only. No internals inferred.

---

## OtterlyAI

### Documented AI visibility workflow

Help Center https://help.otterly.ai/what-is-otterly.ai (December 11, 2026) documents this public workflow:

1. Sign up (trial; no credit card claimed).
2. Add search prompts: natural-language questions. Prompt Research can start from URL, keywords, or brand name.
3. Create a Brand Report connecting prompts, brand, and competitors.
4. Set country context per prompt because results vary by region.
5. Vendor queries selected AI engines daily, or weekly on Premium.
6. Review whether the brand was mentioned, whether the website was cited, and competitor comparison.
7. Run a GEO Audit: crawlability and content checks.

**Verified source observation** from homepage, features, and pricing:

- Engines named: ChatGPT, Google AI Overviews, Google AI Mode, Gemini, Perplexity, Claude, Bing AI Mode, Grok, Meta AI, Naver, DeepSeek. Pricing also lists Meta Muse as a higher-credit engine.
- Features named: AI Prompt Research; Keywords to Prompts; Brand Prompt Research; Query Fan-Out; citation and domain tracking; brand visibility, sentiment, share of voice, Brand Profiling, Brand Visibility Index; crawlability checker; content audit; recommendations; ChatGPT ads/shopping tracking; Google AI Overviews ad tracking; multi-country tracking; CSV export; Data Studio connector; public API; MCP; Agent Analytics.
- Pricing page: every plan includes unlimited brand reports, brands, competitors, team members, countries, and languages.
- Lite: 16 prompts on 4 of 11 engines, daily, 1 workspace, 3 recommendations per week. API/MCP, agent analytics, and Data Studio connector are listed on Lite in a way that the compare table then marks as not included or blank for Lite. Treat Lite integration access as **unavailable/unclear** without a logged-in check.
- Standard: 120 prompts / 15,000 credits; unlimited workspaces; 2,000 API and 2,000 MCP requests/month; Data Studio connector.
- Premium: 403 prompts / 50,000 credits; daily or weekly; higher API/MCP limits.
- Enterprise: custom, from 1,000 prompts.

Credit rules on the pricing FAQ: 1 credit = 1 prompt checked once on 1 engine; Claude and DeepSeek = 3 credits; Grok = 8; Meta Muse = 16; daily tracking counts as 31 checks/month.

Homepage FAQ: results from a manual ChatGPT/Perplexity search may differ because those platforms personalize with memory, history, and location; Otterly aims at “neutral, objective monitoring.” That neutrality claim is a **vendor claim**.

Homepage FAQ: 7-day free trial; pricing starts at $29/month. Features page also says $29/month. Pricing page retrieved in this session displayed **€29 / €189 / €489**. Pricing FAQ: prices in USD or EUR, excluding tax.

**Vendor claim:** 40,000+ marketing pros; Gartner Cool Vendor 2025; G2; customer quotes including “2x increase” in visibility and traffic; features-page stats (900M ChatGPT WAU, 65% zero-click, 6x conversion). None of these were independently verified.

Otterly public pages in this sample document **brand / domain AI visibility**, country context, and GEO audits. They do not document Google Business Profile management, citation building, geo-grid rank tracking, or review generation.

### Public pricing (shown)

From https://otterly.ai/pricing as retrieved 2026-12-19:

| Plan | Displayed monthly price | Default 4-engine prompt allowance |
|---|---|---|
| Lite | €29 / month | 16 prompts, 2,000 credits |
| Standard | €189 / month | 120 prompts, 15,000 credits |
| Premium | €489 / month | 403 prompts, 50,000 credits |
| Enterprise | Custom | From 1,000 prompts |

Annual billing advertised as 15% off. Credit top-ups: Standard +5,000 credits for €65/month; Premium +10,000 credits for €99/month. Homepage/features still say $29.

### Limits observed on public pages

- Prompt capacity depends on engine choice and credit weights.
- Lite: 1 workspace, 3 recommendations/week, no extra credit packs.
- Personalization gap: vendor states monitored answers can differ from a logged-in user’s manual check.
- Local SEO operations (GBP, NAP citations, reviews, geo-grid) are not documented on fetched Otterly pages.
- Factual-accuracy / FactCheck-style claim verification is not named on fetched Otterly pages. Sentiment and brand profiling are named.
- No live prompt run was executed. Accuracy of mention/citation detection is **unavailable**.
- India coverage is implied by “65+ countries” on the features page; a Bengaluru-specific or city-level local prompt mode was not documented on fetched pages. Help Center documents country context, not city/neighborhood context.

### Goal mapping

- **E09:** Strongest public documentation in this packet for prompt libraries, multi-engine mention/citation tracking, competitor share of voice, country context, and stored-answer reporting. Estimates vs observations cannot be separated without product access.
- **E08:** Brand-mention tracking and reports are documented. Local SEO, Search Console, and lead attribution are not documented on fetched pages. Agent Analytics is named for AI crawler/agent engagement.
- **E03:** Public workflow is documented at marketing/help level. Collection internals are vendor-described only at a high level.

---

## Profound

### Official site and documented workflow

After URL verification, Profound’s public workflow on https://www.tryprofound.com/features and https://www.tryprofound.com/features/answer-engine-insights is:

1. Discover prompts via Prompt Volumes (vendor dataset of real user queries) and/or upload custom prompts.
2. Run Answer Engine Insights: visibility score, share of voice, sentiment, keyword themes, citation sources, competitor comparison, regions/topics/personas.
3. Inspect Agent Analytics: AI crawler activity, AI-referred traffic, crawlability/rendering/structured-data gaps.
4. Optionally use FactCheck for inaccurate brand claims and sources.
5. Act through Agents / AI Marketer: briefs, content drafts, CMS staging, with claimed human approval checkpoints.
6. Re-measure visibility. Enterprise tracking is daily.

**Verified source observation:**

- Homepage currently positions Profound as a “B2A marketing platform” / AI Marketer, covering content, social, sponsored answers, launch kits, and outreach drafts, with approval before publish.
- Features page still documents Prompt Volumes, Answer Engine Insights, Agent Analytics, Shopping, and Agents.
- AEI FAQ: query front-end experiences for ChatGPT, Perplexity, Claude, Google AI Overviews, Google AI Mode, Google Gemini, Exa, Muse Spark, Qwen, and DeepSeek. Pricing page lists capability for ChatGPT, Perplexity, Google AI Mode, Gemini, Grok, DeepSeek, Anthropic Claude, Google AI Overviews, Exa Search, Muse Spark, Qwen (11 named).
- AEI FAQ also says Enterprise daily runs across **up to 9** Answer Engines. Pricing page says **up to 11**. Record as a vendor-page conflict.
- AEI FAQ: 30+ languages and 150+ regions.
- AEI FAQ: CSV export of raw insights.
- Features FAQ: Agent Analytics uses server logs (Cloudflare, AWS, Vercel, and more); “no JavaScript to install.”
- Pricing FAQ, last updated November 16, 2026: Starter and Growth plans retired in September 2026; $399 and $499 prices no longer available for new subscriptions. Current public plan: Enterprise, custom.
- Enterprise public inclusions: custom prompt tracking, daily frequency, custom languages/regions, ChatGPT Shopping, Agent Analytics on unlimited domains, CSV/JSON export, API, unlimited seats, SSO/SAML, SOC 2.

**Vendor claim:** browser capture rather than APIs; “1.3B+ real user conversations”; G2 4.6/5 and “#1 ranked for AEO”; customer outcome stats on the homepage (50% visibility lift, 100x revenue, 7x visibility); SOC 2 Type II; Fortune 100 usage.

Profound public pages in this sample document brand/answer-engine visibility, crawler analytics, shopping, and content agents. They do not document Google Business Profile, local citation building, geo-grid rank tracking, or review generation.

### Public pricing (shown)

From https://www.tryprofound.com/pricing:

- Only Enterprise is listed.
- Price: **Custom** / tailored packages. No public dollar amount for a current plan.
- Retired Starter/Growth prices ($399 / $499) are named only as no longer available.
- Agents use credits; package size is set with the accounts team.

### Limits observed on public pages

- No self-serve public price.
- Prompt volume, languages, and regions are custom on Enterprise.
- Engine-count conflict: 9 vs 11 on vendor pages.
- Homepage is agent/workflow marketing; measurement methodology is described on features/AEI pages as vendor claims (browser capture, daily runs).
- Local SEO / GBP / city-level listing workflows: **unavailable** on fetched pages. Region tracking is documented; location-level local-business tracking is not.
- No login, so dashboards, FactCheck accuracy, and Prompt Volumes coverage were not observed.
- Free snapshot CTA exists on the features page; it was not used.

### Goal mapping

- **E09:** Documented prompt volumes, daily visibility runs, citation analysis, sentiment, competitor benchmarking, FactCheck, multi-region tracking. Repeatable independent evaluation was not performed.
- **E08:** Agent Analytics claims AI traffic attribution and conversion connection. Search Console is not named on fetched pages. Local SEO is not documented.
- **E03:** Public capability list only. Browser-capture and dataset-size statements remain vendor claims.

---

## Peec AI

### Documented AI visibility workflow

Homepage, product page, pricing, and docs describe:

1. Build a brand profile from the website; add prompts, topics, personas.
2. Choose models and competitors. Docs: prompts are conversational questions, run daily.
3. Measure visibility (% of AI responses mentioning the brand), position, sentiment, share of voice.
4. Inspect sources/citations; gap analysis where competitors appear and the brand does not.
5. Review brand perception, objections, and fact-check claims against facts the customer sets.
6. Act on ranked recommendations; optional CMS push and Peec Agent drafts with approval.
7. Report via dashboards, CSV, Looker Studio (Advanced+), API (Pro+), MCP (all plans). Homepage also documents GA4 connection for AI-assistant visits and revenue.

**Verified source observation** from https://peec.ai/pricing:

- Brand plans: Starter $95/mo (50 prompts, 3 models, 1 project, 1 country, 500 agent credits); Pro $245/mo (150 prompts, 2 projects, 3 countries); Advanced $495/mo (350 prompts, 5 projects, 3 countries, multi-country, Looker Studio); Enterprise custom.
- Self-serve plans: choose 3 models from ChatGPT, Qwen, Perplexity, AI Overview, AI Mode, Gemini, Naver AI Briefing, ERNIE (Baidu), Bing AI Mode, Meta AI.
- Extra model add-on shown: Starter $30/mo, Pro $70/mo, Advanced $140/mo.
- Annual billing FAQ: 15% discount.
- Unlimited users, languages, and competitors on listed plans.
- **Local GEO** is listed as Included on Starter, Pro, Advanced, and Enterprise.
- Fact-check: 5 / 10 / 25 prompts and 5 / 20 / 50 facts per brand on Starter / Pro / Advanced; unlimited on Enterprise.
- Crawlability audit across 40+ bots; AI referrals; crawl insights with bot-visit caps.
- MCP on every plan; API from Pro; Data Studio from Advanced.

Homepage: “Track 20+ models including ChatGPT, Gemini, AI Mode, and more in each country, down to the city.” Pricing table shows Enterprise “Up to 26 LLM models tracked,” including API-based models. Self-serve remains 3 chosen models.

Docs https://docs.peec.ai/intro-to-peec-ai: Peec states it uses UI scraping / browser automation rather than official APIs, and that this matches logged-out user experience. That collection method is a **vendor claim**. This research did not inspect scrapers or terms compliance.

Product FAQ defines visibility, position, sentiment (0–100), and share of voice, updated daily per engine.

**Vendor claim:** 4000+ brands and agencies; case-study lifts (Sixt 320%, Momentum 10x, Merge 7x); customer quotes including ranking “within 24 hours”; “#1 AI search platform” in docs description; SOC 2 Type II.

Peec public pages document brand AI visibility, source analysis, fact-checking, crawler analytics, and a **Local GEO** plan feature. The fetched pages do not describe Local GEO’s inputs, city coverage, or GBP/citation operations. Local GEO behavior is therefore **unavailable** beyond the feature name and homepage “down to the city” claim.

### Public pricing (shown)

From https://peec.ai/pricing, monthly, brands:

| Plan | Price | Prompts | Models | Projects | Countries |
|---|---|---|---|---|---|
| Starter | $95/mo | 50 | Choose 3 | 1 | 1 |
| Pro | $245/mo | 150 | Choose 3 | 2 | 3 |
| Advanced | $495/mo | 350 | Choose 3 | 5 | 3 |
| Enterprise | Custom | Unlimited | All / up to 26 | Unlimited | Unlimited |

Agency pricing exists according to search discovery (`https://peec.ai/pricing-agencies`) but was not fetched under the extra-URL cap.

### Limits observed on public pages

- Self-serve: 3 models unless add-on purchased.
- Starter: 1 country, 1 project.
- Fact-checking and objections are plan-capped.
- API not on Starter.
- Local GEO is named but not specified on fetched pages.
- Traditional local SEO (GBP, citations, reviews, geo-grid) is not documented on fetched Peec pages.
- Docs mention Copilot; pricing lists Bing AI Mode. Treat as naming inconsistency, not a verified engine test.
- No live tracking run. UI-scraping accuracy is **unavailable**.
- Homepage “Agent surface” / custom agent pages is labeled private beta.

### Goal mapping

- **E09:** Documented prompt tracking, visibility/position/sentiment/SoV, source analysis, fact-checking against customer-set facts, multi-model comparison. Local GEO is named; city-level method is not documented on fetched pages.
- **E08:** Brand mentions, source citations, GA4 AI-referral reporting, crawl logs. Local listing/rank/review workflows are not documented. Lead attribution is claimed via GA4, not independently observed.
- **E03:** Public docs are more specific than marketing pages on metrics and UI-scraping. Internals remain unverified.

---

## Cross-vendor comparison (public docs only)

| Capability | BrightLocal | Otterly | Profound | Peec |
|---|---|---|---|---|
| Traditional local SEO (GBP, citations, geo-grid, reviews) | Documented | Not documented on fetched pages | Not documented on fetched pages | Not documented on fetched pages |
| AI mention / citation tracking | Documented, location-level, 20 prompts, 3 engines on tracker FAQ | Documented, brand-level, multi-engine, country context | Documented, brand-level, daily Enterprise tracking | Documented, brand-level, daily, 3 self-serve models |
| Local / geo AI tracking | Core product claim | Country context documented; city-level not documented | 150+ regions claimed; location-level local tracking not documented | “Local GEO” included; “down to the city” claimed; method unavailable |
| Factual accuracy checks | Not named as FactCheck on fetched pages | Not named on fetched pages | FactCheck named | Fact-check vs customer-set facts, plan-capped |
| Public numeric price | Yes | Yes, currency varies by page | No; Enterprise custom | Yes |
| Independent accuracy test | Not performed | Not performed | Not performed | Not performed |

**Hypothesis, not a finding:** A small local startup would still need a separate local-SEO data path if BrightLocal’s listed countries exclude the target market. That fit judgment belongs to later A4/A5 synthesis, not this packet.

---

## What this packet did not establish

- Live product behavior, login-only dashboards, or trial data.
- Whether vendor scores match manual ChatGPT/Google AI checks.
- Search Console connectors except BrightLocal’s platform “works with” list.
- India/Bengaluru coverage for BrightLocal (explicitly unlisted) or city-level coverage for Otterly/Profound/Peec beyond marketing claims.
- OSS equivalents and buy/reuse/build choices (E04 matrix work is later).
- Community evidence (A3).
- Any ranking, citation, or lead-generation outcome.

---

## Source list

All retrieved 2026-12-19.

1. https://www.brightlocal.com/
2. https://www.brightlocal.com/pricing/
3. https://www.brightlocal.com/platform/
4. https://www.brightlocal.com/local-seo-tools/local-ai-visibility/
5. https://www.otterly.ai/
6. https://otterly.ai/pricing
7. https://otterly.ai/features
8. https://help.otterly.ai/what-is-otterly.ai
9. https://www.profound.com/
10. https://www.tryprofound.com/
11. https://www.tryprofound.com/pricing
12. https://www.tryprofound.com/features
13. https://www.tryprofound.com/features/answer-engine-insights
14. https://www.peec.ai/
15. https://peec.ai/pricing
16. https://peec.ai/product/ai-visibility
17. https://docs.peec.ai/intro-to-peec-ai
