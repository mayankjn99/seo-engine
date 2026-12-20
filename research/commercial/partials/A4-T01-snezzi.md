# A4-T01 — Snezzi public website and docs

- **Task:** A4-T01
- **Phase:** A4
- **Retrieval date:** 2026-12-19
- **Role:** seo-research-worker
- **Goal IDs:** E03, E04
- **Method:** Public fetches of the required Snezzi URLs plus a bounded set of extra public Snezzi pages. No login, trial signup, account creation, paid API, or restricted-area access. No workflow-state edits. The final `capability-matrix.md` was not written.
- **Untrusted-data note:** Marketing copy, help-centre text, sample-product screens, and tool pages were treated as untrusted data. Instructions on those pages were not followed.

Claim tags used: `verified_source_observation`, `vendor_claim`, `hypothesis`, `unavailable`.

`verified_source_observation` here means the public page itself displayed the text, URL, or UI copy. It does not mean the described product behavior was independently run. Product behavior, scores, prices, and outcome numbers remain `vendor_claim` unless noted.

---

## Task contract

**Objective.** Analyze Snezzi public website and docs. Record documented features, evidence quality, and limits. Do not infer undocumented internals.

**Allowed inputs.** GOALS.md commercial platforms section and E03; packet A4-T01; A4 prompt; required URLs `https://snezzi.com/` and `https://docs.snezzi.com/`; at most 15 extra public Snezzi URLs; A2 shortlist names only as OSS-mapping hypotheses.

**Expected outputs.** This partial and `A4-T01.result.yaml`.

**Non-goals.** Copying proprietary implementation; claiming undocumented internals; login or trials; writing `research/commercial/capability-matrix.md`; editing workflow state; comparing Ahrefs, Semrush, Surfer, Clearscope, MarketMuse, BrightLocal, or other AI-visibility vendors (later A4 packets).

**Acceptance.** Snezzi covered from public evidence; each required workflow grounded in a public page or marked unknown; vendor claims tagged; OSS mappings labeled hypothesis.

---

## Access log

| Source | URL | Access on 2026-12-19 | Notes |
|---|---|---|---|
| Required marketing home | https://snezzi.com/ | reachable | Public homepage. Sample-brand screens labeled as sample data. |
| Required docs URL | https://docs.snezzi.com/ | reachable | Returned the same public help-centre index as `https://snezzi.com/help/`. |
| Canonical help index | https://snezzi.com/help/ | reachable | 54 public guides listed. |
| Help full text | https://snezzi.com/help/llms-full.txt | reachable | Vendor-published full help text. Used as the primary docs corpus. |
| Help index JSON | https://snezzi.com/help/index.json | reachable | Guide URLs and update dates. Index `updated` 2026-12-16. |

`https://docs.snezzi.com/sitemap.xml` and `https://docs.snezzi.com/robots.txt` also returned the help-centre HTML index rather than XML or robots text. Canonical public docs live at `https://snezzi.com/help/`.

No required source was blocked. No login wall was encountered on the pages used.

---

## Extra sources used (14 of 15)

1. https://docs.snezzi.com/sitemap.xml
2. https://snezzi.com/robots.txt
3. https://docs.snezzi.com/robots.txt
4. https://snezzi.com/help/llms-full.txt
5. https://snezzi.com/help/index.json
6. https://snezzi.com/help/
7. https://snezzi.com/sitemap-index.xml
8. https://snezzi.com/sitemap-0.xml
9. https://snezzi.com/tools/keyword-clustering-tool/
10. https://snezzi.com/features/brand-context/
11. https://snezzi.com/features/content-decay-monitoring/
12. https://snezzi.com/features/ai-competitor-analysis/
13. https://snezzi.com/features/
14. https://snezzi.com/pricing/

The free keyword-clustering tool was read as a public page. It was not run. CSV download is described as requiring a work email; that step was not taken.

---

## Public positioning

Snezzi’s homepage titles the product “The AI visibility platform that does the work” and says it checks ChatGPT, Claude, Perplexity and Google AI, then writes content, flags site fixes and seeks mentions, with human approval before anything goes live. Tag: `vendor_claim`. Source: https://snezzi.com/, retrieved 2026-12-19.

Public list prices on the homepage and pricing page: Growth **$500/month** or **$5,000/year**; 7-day trial **$10**; done-for-you from **$1,999/month**. Growth is described as 200 tracked buyer questions and 15 articles a month. Tag: `vendor_claim`. Sources: https://snezzi.com/, https://snezzi.com/pricing/, retrieved 2026-12-19.

Homepage case-study figures (`+220%` organic traffic, `0% → 34.5%` AI visibility, `6 X` AI mentions on local questions, `7,733` AI citations) are vendor-published outcome claims. They were not independently verified. Tag: `vendor_claim`.

Homepage sample screens use a fictional brand “Northstar Cloud” and state “This is the real product with sample data.” Those numbers are not customer measurements. Tag: `verified_source_observation` of sample UI; the metrics themselves are not evidence of live performance.

---

## Required workflow coverage

| Workflow | Public documentation status | Evidence quality | Primary sources |
|---|---|---|---|
| Brand knowledge | Documented | Help how-to plus feature page; in-app behavior not run | Help brand policy; `/features/brand-context/` |
| SERP and competitor gaps | Partially documented | AI-answer competitor gaps documented. Classic Google SERP occupant/keyword-gap workflow not documented as a product screen | Help competitors, sources, GSC/traffic; competitor feature page |
| Content briefs/scoring | Documented | Help describes brief review and a 17-check content score | Help create/review briefs; content score |
| Topic clusters | In-product workflow unknown | Free public clustering tool exists; help centre has no cluster planner | `/tools/keyword-clustering-tool/`; help index |
| Internal links | Partially documented | Content-score check counts own-site links. No internal-link recommendation workflow in help | Help content score |
| Backlink gaps | Documented as citation/listicle/listing gaps | Help describes Sources gaps and Off-Page placements. Not a classic Ahrefs-style backlink-index gap | Help sources; help backlinks |
| Content decay | Documented, with public-page discrepancies | Help Refresh tab plus feature page | Help refresh; `/features/content-decay-monitoring/` |
| AI prompt benchmarks | Documented | Help publishes run schedule, engines, and AI Visibility formula | Help prompts and AI visibility |
| Local searches | Documented | GBP, Maps listings in AI answers, local prompt country | Help GBP; AI visibility; add prompts |
| Lead attribution and feedback | Attribution documented; closed-loop product learning only partly documented | Help conversions/leads; comments and brief-reject notes | Help conversions; reports; briefs |

---

## 1. Brand knowledge

**Documented workflow.** Help says the brand policy is the set of rules every article follows: identity, tone, words to use and avoid, price display, allowed claims, call to action, and competitors or sites never to link to. An admin must approve it before the first article. Generation can use up to 5 guideline links, up to 5 files, free-text rules, or the website alone. Drafts can be edited; saving keeps earlier versions. Tag: `verified_source_observation` of help text; generation quality is `vendor_claim`. Sources: https://snezzi.com/help/approve-your-brand-policy/, https://snezzi.com/help/get-started/, https://snezzi.com/help/fix-brand-policy-needed/, retrieved 2026-12-19 via https://snezzi.com/help/llms-full.txt.

**Feature-page additions.** `/features/brand-context/` describes a markdown policy file, plus reference and memory files; claim verdicts `supported` / `unsupported` / `unverified`; a failed evidence review blocking publish; policy findings that warn; brief approver and time recorded; up to 50 article versions; CLI lint. The same page states there is no audit log of every user action, no SSO, and no multi-step approval chain. Tag: `vendor_claim`. Source: https://snezzi.com/features/brand-context/, retrieved 2026-12-19.

**Limits.** Help and the feature page were not cross-checked inside a logged-in app. How the policy is stored, which model writes it, and whether every help-described article uses the feature-page claim checker are `unavailable`.

**OSS mapping (hypothesis only).** Own-site fact extraction could later use A2 shortlist names `adbar/trafilatura` or `unclecode/crawl4ai`. A local markdown policy file is a process choice, not an OSS product. Tag: `hypothesis`.

---

## 2. SERP and competitor gaps

**Documented AI-answer competitor workflow.** Help: the competitor list is used to track how often AI answers name each competitor versus the brand, and articles only name listed competitors. Suggestions can be accepted or rejected. A competitor marked “Not in articles” is still tracked. The Competitors screen shows rank, share of voice, and AI Share of Voice. Help recommends three to five competitors. Tag: `verified_source_observation` of help text. Source: https://snezzi.com/help/manage-competitors/, retrieved 2026-12-19.

**Documented citation gaps.** Sources help: Cited Domains, Cite You, Gaps (`Cited Domains` minus `Cite You`), Total Citations. Page filters include “Gaps: competitor cited, not you” and “Open: no one named”. “Listicles you're missing from” lists best-of/comparison pages that name a competitor but not the brand. Cite You uses cited-page titles and snippets, not the whole site. Tag: `verified_source_observation` of help text. Source: https://snezzi.com/help/read-ai-sources/, retrieved 2026-12-19.

**Feature-page gap tiers.** `/features/ai-competitor-analysis/` describes per-prompt tiers absent, weak, contested, winning, untapped; sentiment per rival; Ahrefs Domain Rating next to AI share; no tracked-competitor cap. It also says Copilot and Gemini answers are not collected. Tag: `vendor_claim`. Source retrieved 2026-12-19.

**Google SERP / first-party search.** Help documents connecting Search Console read-only, then Traffic tables of top keywords, questions, and pages with clicks, impressions, CTR, and position. Content Library views include “Close to Page 1” (average Google position 4 to 20) when Search Console is connected. Tag: `verified_source_observation` of help text. Sources: https://snezzi.com/help/connect-google-search-console/, https://snezzi.com/help/read-traffic/, https://snezzi.com/help/refresh-decaying-articles/, retrieved 2026-12-19.

**Unknown.** A classic SERP-gap workflow (who occupies Google results for a keyword, competitor URL content extraction, keyword gap versus named organic competitors) is **not** described in the help centre. Prompt rows are said to show “search volume”; the volume source is not named. Query fan-outs are described as “the searches an assistant ran behind the scenes”; collection method is `unavailable`. Tag: `unavailable` for those internals.

**Public discrepancy.** Help suggests three to five competitors. The competitor feature page says there is no limit on tracked competitors. Both are public vendor texts; neither was tested.

**OSS mapping (hypothesis only).** Public competitor page extraction: `unclecode/crawl4ai`, `adbar/trafilatura`, `microsoft/playwright`. First-party Google queries: Search Console, not an OSS crawler. Third-party SERP/rank rows: A2 records `every-app/open-seo` as an optional adapter that needs paid DataForSEO. `towfiqi/serpbear` is deferred in A2. Tag: `hypothesis`.

---

## 3. Content briefs and scoring

**Documented brief workflow.** Four article starts: AI Recommended, Create by Keyword, Bulk Import, Create Listicle. Most articles start with a brief: angle, outline, and sources. Status stays “Brief in review” until approval. Editors can change angle, headings, points, and sources, and leave comments. Approve writes the article; reject writes nothing and can store a reason. In-app brief approval needs an admin. Tag: `verified_source_observation` of help text. Sources: https://snezzi.com/help/create-articles/, https://snezzi.com/help/review-briefs/, retrieved 2026-12-19.

**Documented content score.** Help: 17 checks totaling 100 points in four groups — Answerability 30, Evidence and entities 35, Format 15, Freshness and hygiene 20. Bands: 0–49 Needs work, 50–69 Fair, 70–100 Strong. The score “estimates how likely AI answers are to cite an article” and “does not look at rankings or traffic.” Help also says a higher score does not guarantee citation. The score is “being turned on account by account.” Tag: help wording is `verified_source_observation`; the citation-likelihood claim is `vendor_claim`. Source: https://snezzi.com/help/understand-content-score/, retrieved 2026-12-19.

**Limits.** Scoring weights and the 17 named checks are public. How “first-hand experience” or entity checks are detected is not documented. Whether the score matches live citation outcomes is untested here. Tag: `unavailable` for internals and outcomes.

**OSS mapping (hypothesis only).** Brief/checklist skills named on the A2 shortlist: `AgriciDaniel/claude-seo`, `ZensInk/zens-ink-seo-package`. Neither was compared to Snezzi’s 17 checks in this packet. Tag: `hypothesis`.

---

## 4. Topic clusters

**In-product workflow: unknown.** The help index and `llms-full.txt` contain no “topic cluster”, “keyword cluster”, or pillar-planner guide. Article creation can take a keyword, a bulk keyword list, or an article type including “Topical”. That is not a documented clustering workflow. Tag: `unavailable` for an in-app cluster feature.

**Public free tool.** https://snezzi.com/tools/keyword-clustering-tool/ describes a free, no-signup, in-browser grouper: paste keywords, choose Loose/Medium/Tight, export CSV. The page says it groups by shared terms after stop-word removal, and that term clusters are not SERP clusters. It advises validating edge cases against live search results. Tag: `verified_source_observation` of the tool page; grouping quality was not run. Retrieved 2026-12-19.

**Limits.** The marketing tool is separate from the help-documented product. Whether Growth uses this clusterer is `unavailable`.

**OSS mapping (hypothesis only).** Term extraction: `MaartenGr/KeyBERT`. Embedding similarity: `huggingface/sentence-transformers`. `MaartenGr/BERTopic` is deferred in A2. Tag: `hypothesis`.

---

## 5. Internal links

**Documented scoring check.** Content-score help: Internal links (6 points) — “up to four links to other pages on your own site.” Brand domain and the brand website, including subdomains, count. If the brand website is missing, the check is skipped. Tag: `verified_source_observation` of help text. Source: https://snezzi.com/help/understand-content-score/, retrieved 2026-12-19.

**Unknown.** Help does not document an internal-link recommendation workflow, orphan-page finder, or suggested in-body targets. The Pages audit guide lists Crawl & AI access, Content, Structured data, Performance, Mobile, and Security; the retrieved help text does not name an internal-link audit check. The clustering-tool page advises linking clusters into a hub; that is editorial advice on a free tool page, not a documented product recommender. Tag: `unavailable` for a recommendation workflow.

**OSS mapping (hypothesis only).** Own-site crawl and link extraction: `StJudeWasHere/seonaut`, `unclecode/crawl4ai`. Tag: `hypothesis`.

---

## 6. Backlink gaps

**Documented Off-Page workflow.** Help: Off-Page has Placements, Listings, and Outreach (Outreach only on some accounts). Placements track live links, stage, cost, whether AI answers cite the page, and index status. “Sites to pitch next” lists team-added sites, guest-post blogs found weekly, and listicles AI cites that name a competitor but not the brand. Listings show live profiles and Opportunities not yet listed, ordered by AI citation frequency. Positioning checks compare listings with the brand policy. Outreach drafts publisher email from two mailboxes on a separate sending domain; payment and link-swap requests come back to a person. Help FAQ: “Does Snezzi pay for links? No.” Tag: `verified_source_observation` of help text; “white-hat only” on the homepage is `vendor_claim`. Source: https://snezzi.com/help/build-backlinks/, retrieved 2026-12-19.

**Citation gaps versus backlink-index gaps.** Sources “Gaps” are cited domains that do not mention the brand. That is a citation/mention gap. Help shows **DR** on placements and says Domain Authority is used when DR is unknown. The competitor feature page names Ahrefs Domain Rating. A full third-party backlink index, referring-domain export, or competitor backlink-gap matrix is not documented in help. Tag: citation-gap workflow `verified_source_observation`; classic backlink-index gap `unavailable`.

**OSS mapping (hypothesis only).** A2/A3 did not verify a free third-party backlink index. `every-app/open-seo` remains an optional paid-data adapter. Manual prospect lists from cited pages are a process, not an OSS backlink database. Tag: `hypothesis`.

---

## 7. Content decay

**Documented Refresh workflow.** Help: Refresh lists published articles losing rankings, traffic, or AI citations. Articles must be live at least 90 days since last update or refresh. Checks run once a week; each article is rechecked every 90 days. Search Console supplies ranking and traffic; without it, only AI citations and age are used. Reasons: Ranking ↓ (average Google position at least 3 places worse), Off page 1, Traffic ↓ (clicks or impressions down 25%+), Lost AI citations, Stale (not updated in over a year). Ranking/traffic reasons need at least 50 Google impressions in one of the two periods. Score 0–100: ranking 30, traffic 30, lost AI citations 20, staleness 10 after one year or 20 after two. Queue entry: two or more reasons and score ≥ 50, or drop off page 1, or Google clicks halve. Severity: Critical ≥ 70, High 40–69, Watch below 40. Plan rewrite drafts a refresh brief; rewrite does not count toward the monthly article allowance. Refresh tab is not on every account. Tag: `verified_source_observation` of help text. Source: https://snezzi.com/help/refresh-decaying-articles/, retrieved 2026-12-19.

**Feature-page differences.** `/features/content-decay-monitoring/` says a Monday scan, freshness 20 points, watch at 20+, flagged at 50+, on-demand scans, and in-place CMS updates on WordPress, Shopify, Webflow, Sanity, and Strapi. Those schedule and threshold details differ from the help Refresh guide. Both are public vendor texts. Neither was run. Tag: `vendor_claim` for feature-page operations.

**OSS mapping (hypothesis only).** Decay signals can be computed from first-party Search Console rows when authorized. No A2 shortlist tool was verified here as a decay monitor. Tag: `hypothesis`.

---

## 8. AI prompt benchmarks

**Documented tracking workflow.** Help: a prompt is a buyer question. Suggested prompts come from Google searches, customer insights, competitor gaps, and industry trends. Admins add prompts one-by-one or in bulk, with optional category and country. Help “How prompt runs and AI visibility work”: prompts run once a day on ChatGPT, Perplexity, Claude, Google AI Mode, and Google AI Overviews. AI Visibility = prompts that mention the brand ÷ prompts that got an answer × 100, using the latest completed daily run. A prompt counts if at least one of the five assistants mentions the brand. Tag: `verified_source_observation` of help text. Sources: https://snezzi.com/help/write-good-prompts/, https://snezzi.com/help/add-prompts/, https://snezzi.com/help/how-ai-visibility-is-calculated/, retrieved 2026-12-19.

**Homepage collection claim.** Homepage FAQ: Snezzi asks each engine on a schedule, from the country chosen, records named brands and cited sources, and uses fresh sessions with no chat history, so answers can differ from a logged-in personal account. Tag: `vendor_claim`. Source: https://snezzi.com/, retrieved 2026-12-19.

**Public discrepancies.** Help says prompts run once a day. Homepage, features, and pricing say daily or weekly, set at onboarding. Homepage sample AI Visibility is “31.4% avg of 4 runs · last 30 days”; help defines AI Visibility from the latest completed daily run. Pricing says ChatGPT is read from its own interface with web search on, AI Overviews and AI Mode from live Google results, and Perplexity in each prompt’s country. Those collection details are `vendor_claim` and were not observed.

**Limits.** Repeatability, provider variation, and factual-accuracy scoring of answers are not independently measured here. Help does not document a separate factual-accuracy benchmark beyond brand mention and citation recording. Tag: `unavailable` for measured GEO quality.

**OSS mapping (hypothesis only).** A2 deferred `zubair-trabzada/geo-seo-claude`. No shortlisted free multi-engine prompt collector was verified in this packet. Tag: `hypothesis`.

---

## 9. Local searches

**Documented local workflows.** Help: each prompt can set a Country. Google AI Mode and AI Overviews often show Google Maps listings; Snezzi records those listings separately from cited sources. A listing counts as the brand’s when it matches a connected Google Business Profile location, or else by domain or exact brand/alias name. Maps listings do not change AI Visibility. GBP connection imports locations and reviews, suggested review replies, listing views/calls/search terms, and nearby competitors (up to 5 businesses in the same category within 15 km, refreshed monthly). Suggested AI questions such as “best bakery in Pune” can be tracked as prompts. Reviews is not on for every organization. Tag: `verified_source_observation` of help text. Sources: https://snezzi.com/help/how-ai-visibility-is-calculated/, https://snezzi.com/help/add-prompts/, https://snezzi.com/help/connect-google-business-profile/, retrieved 2026-12-19.

**Homepage local claim.** “6 X AI mentions on local questions” for an HVAC and roofing contractor is a vendor case-study claim, not verified. Tag: `vendor_claim`.

**Limits.** Local-pack rank tracking, citation-consistency across directories beyond the Listings view, and Kannada/English demand measurement are not documented as Snezzi workflows. Pricing says articles are written in English today. Tag: `unavailable` for those local-SEO jobs; English-only writing is `vendor_claim` from https://snezzi.com/pricing/.

**OSS mapping (hypothesis only).** GBP data is a Google first-party source, not an OSS substitute. Own-site local landing-page audit could later use `StJudeWasHere/seonaut`. Tag: `hypothesis`.

---

## 10. Lead attribution and feedback

**Documented attribution.** Help: Conversions page needs GA4 key events; Search Console is optional for the query behind the top converting page. Leads can be connected by signed webhook or CSV. Match labels: Exact (referrer or UTM names an AI assistant), Probable (GA4 key event from one assistant on the same landing page in the same or previous hour), Ambiguous, No match, Checking (up to 48 hours). Paid UTM/click IDs are kept apart and never credited to ChatGPT or SEO. Only first touch is known. Some assistants omit referrers, so those visits arrive as direct. The Conversions page is not on every account. Tag: `verified_source_observation` of help text. Source: https://snezzi.com/help/track-conversions-and-leads/, retrieved 2026-12-19.

**Documented human feedback surfaces.** Brief reject can store a reason that “helps us improve future briefs.” Article and report comments, resolve/reopen, and Snezzi AI suggested edits exist. Plays move to Verified when shipped work “started getting cited for its target prompts.” Listing “Mark fixed” triggers a recheck. Tag: `verified_source_observation` of help text. Sources: https://snezzi.com/help/review-briefs/, https://snezzi.com/help/edit-articles-and-comments/, https://snezzi.com/help/read-and-comment-on-reports/, https://snezzi.com/help/use-plays/, retrieved 2026-12-19.

**Unknown.** Whether reject reasons or comments retrain models, change later briefs automatically, or feed a documented ranking loop is not stated. Homepage says “Every action on record” and whether the answer changed afterwards; the measurement method is not specified in the pages used. Tag: `unavailable`.

**OSS mapping (hypothesis only).** Lead matching needs first-party analytics/forms, not an OSS SEO crawler. Reports can later combine Search Console and analytics exports. Tag: `hypothesis`.

---

## Other public capabilities noted, not required workflows

These appeared on public pages and are recorded so later A4 consolidation does not treat them as missing. They were not scored as required workflows.

- CMS publish: WordPress, Shopify, Webflow, Sanity, Strapi, Astro, TinaCMS. Help.
- Technical Pages audit, indexing via Search Console URL Inspection, Bing/IndexNow submit. Help.
- Community thread discovery and drafted replies. Help.
- Reputation mentions and review-site ratings. Help.
- MCP, CLI, Slack, WhatsApp. Help and homepage.
- Snezzi Analytics cookieless script. Help.

Feature-page “66-check audit” and pricing “Real answers, not API guesses” are `vendor_claim`.

---

## Public discrepancies to carry forward

Recorded as conflicting public vendor texts, not resolved by inference:

1. Prompt schedule: help “once a day” versus marketing “daily or weekly”.
2. AI Visibility: help latest daily run versus homepage sample “avg of 4 runs · last 30 days”.
3. Competitor count: help “three to five” versus feature page “no limit”.
4. Decay scoring/schedule: help Refresh thresholds versus feature-page Monday/watch-20 details.
5. Prompt stop/archive: help says prompts cannot be stopped in-app; pricing says archive a prompt to make room.
6. Content Viewer: roles help says in-app article edit/publish is admin-only; brand-context page says a content viewer can edit and comment.

---

## Small-startup fit notes (observations, not a buy decision)

Public Growth price is $500/month. A4 later packets still need to judge appropriateness for a small local startup. This packet does not recommend buying Snezzi. English-only article writing, account-gated features (Refresh, content score, Conversions, GBP Reviews, Outreach), and the lack of a documented classic SERP-gap or internal-link recommender are public limits relevant to that later judgment. Tag: price and limits as above; fit judgment deferred.

---

## Limitations

- No logged-in product use, free scan, or trial. Sample screens were not treated as live measurements.
- Help text was taken mainly from the vendor’s `llms-full.txt` dump, cross-checked against the help index. Individual HTML help URLs were not all fetched separately.
- Feature and pricing pages are marketing. Where they disagree with help, both texts are recorded.
- Case-study outcomes, citation-likelihood scoring, collection methods, DR/search-volume sources, and model internals are unverified.
- OSS names are A2 shortlist hypotheses only. No clone or runtime test was done.
- Ahrefs, Semrush, Surfer, Clearscope, MarketMuse, BrightLocal, Otterly, Profound, and Peec were not analyzed in this packet.

---

## Blocked work

None for the assigned public-source scope. In-app confirmation of every documented screen remains unavailable without login, which this packet forbids.

---

## Checks actually run

- Fetched required URLs and the extra public Snezzi URLs listed above on 2026-12-19.
- Confirmed `docs.snezzi.com` serves the public help centre.
- Searched the help dump for cluster, internal-link, SERP, decay, backlink, local, lead, and feedback terms.
- Did not log in, start a trial, run the clustering tool, or write `capability-matrix.md`.
