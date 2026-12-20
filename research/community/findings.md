# A3 — Community findings

- **Task:** A3-T04
- **Phase:** A3
- **Goal IDs:** E02, E04
- **Retrieval date of cited sources:** 2026-12-19
- **Synthesis date:** 2026-12-19
- **Role:** seo-research-worker
- **Inputs reconciled:** `research/community/partials/A3-T01-official-techseo.md`, `A3-T01.result.yaml`, `A3-T02-local-circular.md`, `A3-T02.result.yaml`, `A3-T03-content-links-geo.md`, `A3-T03.result.yaml`
- **Method:** Consolidate the three A3 partials. Worker `status_claimed` values were ignored. Each row below is traced to a cited URL and a partial finding ID. No live re-fetch, paid API, Search Console login, SERP crawl, tool implementation, or workflow-state edit was performed in this packet.

Claim tags: `verified_source_observation`, `community_anecdote`, `vendor_claim`, `hypothesis`, `unavailable`.

Outcome labels: `verified_outcome` means the cited source itself documents the fact (official policy text, retrieved page state, or retrieved rule text). `anecdote` means a self-report, unreplicated experiment, or vendor study that was not independently rerun.

This file is community and industry evidence for later engine work. It is not a commercial capability matrix, not a Gudswap audit, and not a ranking or citation forecast.

---

## Task contract

**Objective.** Consolidate A3 partials into a source-linked evidence table, prioritized techniques, rejected myths, and honest evidence status.

**Allowed inputs.** A3 prompt; the six partial artifacts listed above.

**Expected outputs.** This file and `research/community/A3-T04.result.yaml`.

**Non-goals.** Commercial platform analysis; implementing tools; editing workflow state; Gudswap changes; inventing demand, rankings, or community consensus.

**Acceptance.** Each prioritized technique has a relevant source and honest evidence status; documented practices are distinguished from untested hypotheses; anecdote is distinguished from verified outcome; missing or weak evidence is marked; rejected myths or tactics are listed; no fabricated community consensus.

---

## Reconciliation notes

Partial workers claimed `PASS`. Those claims are not used as a gate. The following source-level issues were kept visible rather than smoothed over:

| Issue | What the partials actually record | Synthesis treatment |
|---|---|---|
| T01 Reddit comments | www.reddit.com thread fetches returned original posts without comment bodies; old.reddit.com returned HTTP 403 | Comment-level T01 claims stay `unavailable` unless the original post itself was retrieved |
| T01 extra-source overrun | A 13th extra URL was fetched after the 12-source cap and excluded from T01 findings | That excluded thread is not used here |
| T01 core-update date | Search Engine Roundtable reported that the December 2026 core update completed on 2026-12-18; Search Status Dashboard was not fetched | Date stays a `vendor_claim`. Official core-update *process* is separately documented |
| T02 geotag result tag | `A3-T02.result.yaml` tags the geotag claim as `community_anecdote`. The partial splits F08 (Reddit anecdote) and F09 (Search Engine Land study tagged `vendor_claim`) | Both tags are kept. The SEL study is not recast as a community anecdote |
| T02 subscriber counts | r/bangalore showed 297K in one fetch and about 1.12 million in a later JSON fetch | Discrepancy recorded; neither count is treated as verified audience size |
| T03 extra sources | Packet extra-source list has 12 URLs. Findings F10, F24, F29, and F30 cite additional Semrush/SEJ article URLs that the partial classifies as investigations of required industry hosts | Those URLs are used only as T03 recorded them. They remain `vendor_claim` |
| T03 FAQ rich-result comment | A commenter claimed Google stopped showing FAQ rich results for every site in May; T03 did not check official docs | Left unverified |
| Official `site:` pairing | Starter guide recommends `site:` as a first check; the operator page says `site:` is not exhaustive | Both official statements are kept |
| Community samples | T01, T02, and T03 each record that consensus was not established | This synthesis also claims no community consensus |

No live ranking, index, citation, GBP, or Search Console measurement was present in the partials. Official documents are treated as verified *guidance or policy*, not as verified ranking outcomes.

---

## 1. Source-linked evidence table

Cost is the cost of the documented practice or of collecting the evidence, not a ranking-value estimate. Business fit is applicability to later engine work and to the Gudswap use case named in GOALS.md. Proposed validation is a later measurement, not a result of this packet.

| ID | Source | Date | Technique | Strength | Limitations | Cost | Business fit | Proposed validation | Claim tag | Anecdote vs verified outcome |
|---|---|---|---|---|---|---|---|---|---|---|
| E01 | https://developers.google.com/search/docs/fundamentals/seo-starter-guide | 2026-12-19 | Follow Search Essentials; treat indexing and first-place ranking as unguaranteed; wait weeks after changes | High as official guidance; none as a ranking experiment | Guidance only. Timing: hours to several months | Free | Engine audit caveats (E06 later); all later SEO work | Record the caveat on every audit. After a live property exists, compare Search Console windows over weeks | verified_source_observation | verified_outcome (official statement). Ranking effect unmeasured |
| E02 | https://developers.google.com/search/docs/fundamentals/creating-helpful-content ; https://developers.google.com/search/docs/fundamentals/seo-starter-guide | 2026-12-19 | Publish original, people-first, current pages with descriptive titles, unique descriptions, and descriptive link text | High as official content standard; none as a ranking experiment | Self-assessment questions, not a scoring algorithm. Google’s “more than any of the other suggestions” wording is qualitative | Free guidance; production cost is editorial time | E07 content planning; G05 articles; G08 entity descriptions | Quality checklist against the official questions. Later: Search Console queries and clicks for published URLs | verified_source_observation | verified_outcome (official statement) |
| E03 | https://developers.google.com/search/docs/fundamentals/seo-starter-guide ; https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview | 2026-12-19 | Rely on crawlable internal links; submit a sitemap as an optional discovery aid | High as official guidance | Sitemap does not guarantee crawl or index. Google says a small site of about 500 pages or fewer may not need a sitemap if comprehensively linked. “About 500” is Google’s rough guidance | Free | E06 sitemap and internal-link audits; small-site Gudswap later | Fetch robots, sitemap, and internal links on a live site. Confirm important URLs are linked even if omitted from the sitemap | verified_source_observation | verified_outcome (official statement) |
| E04 | https://developers.google.com/search/docs/crawling-indexing/robots/intro | 2026-12-19 | Use robots.txt to manage crawl traffic; use `noindex` or password protection to keep a page out of Search | High as official guidance | Other crawlers may ignore robots.txt. A disallowed URL can still be indexed if linked elsewhere | Free | E06 robots and indexability audits | Compare robots.txt, robots meta, and URL Inspection on a verified property | verified_source_observation | verified_outcome (official statement) |
| E05 | https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls ; https://developers.google.com/search/docs/fundamentals/seo-starter-guide | 2026-12-19 | Prefer one URL per piece of content; redirect duplicates or use `rel="canonical"` | High as official guidance | Google may still choose a different canonical. Starter guide says engines can often figure duplicates out. Duplicate URLs are inefficient; they are not a manual-action penalty | Free | E06 canonical audits | Check redirects, self-referential canonicals, and conflicting signals on a live site | verified_source_observation | verified_outcome (official statement) |
| E06 | https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics ; https://developers.google.com/search/docs/fundamentals/seo-starter-guide | 2026-12-19 | Let Google see the page as a user does; use crawlable `<a href>` links, meaningful status codes, and URL Inspection | High as official guidance | Live URL Inspection was not run. Rendering can lag. Non-200 pages may skip rendering | Search Console is free after property verification | E06 rendering audits; later G03 | URL Inspection plus a rendered-HTML fetch on target URLs | verified_source_observation | verified_outcome (official statement). Live render timings unmeasured |
| E07 | https://developers.google.com/search/docs/monitor-debug/search-operators/all-search-site | 2026-12-19 | Use `site:` as a debugging hint; use URL Inspection when a URL is missing | High as official limitation | Starter guide still recommends `site:` as a first check. Bigger sites should not expect every URL in `site:` results. Live `site:` queries were not run | Free | E06 index-coverage audits | Do not count indexed URLs from `site:`. Use URL Inspection / Page indexing for a verified property | verified_source_observation | verified_outcome (official statement) |
| E08 | https://developers.google.com/search/docs/crawling-indexing/large-site-managing-crawl-budget | 2026-12-19 | Apply crawl-budget work only to large or rapidly changing sites | High as official scope | Thresholds are rough estimates. Small sites whose pages are crawled the same day they are published are told they do not need this guide | Free | E06: avoid over-scoping crawl-budget work for a small site | Measure crawl stats only if the site meets Google’s large-site classes | verified_source_observation | verified_outcome (official statement) |
| E09 | https://developers.google.com/search/docs/appearance/core-updates ; https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops | 2026-12-19 | After a core update, wait for completion plus at least a week; separate algorithm, technical, security, spam, seasonality, and site-move causes | High as official diagnostic method | Search Status Dashboard was not fetched. Recovery is not guaranteed | Search Console and Google Trends are free Google products | E06/E08 interpretation of later traffic drops | Confirm update completion on the official dashboard; compare 16-month Search Console windows | verified_source_observation | verified_outcome (official process). December 2026 completion date remains a vendor report (E28) |
| E10 | https://support.google.com/business/answer/7091 ; https://support.google.com/business/answer/3038177 | 2026-12-19 | Verify the Business Profile; keep a real-world name, accurate address or service area, and fewest accurate categories; add photos; respond to reviews | High as official help and guidelines; none as a ranking experiment | Algorithm details stay confidential. “More reviews and positive ratings can help” is Google’s qualitative claim. Virtual offices and unstaffed co-working listings are ineligible | Free Google product | G04 local SEO; E08 local listing checks later | Live GBP audit of name, categories, address/service area, hours, and photos. Demand volumes still unmeasured | verified_source_observation | verified_outcome (official help text) |
| E11 | https://support.google.com/contributionpolicy/answer/7400114 | 2026-12-19 | Solicit only genuine reviews, without incentives or pressure for specific content or ratings | High as official policy | Policy text is not a detection-rate measurement | Free | G04 fake-review exclusion | Review-request drafts must match this policy. Enforcement outcomes were not independently verified (E24) | verified_source_observation | verified_outcome (official policy text) |
| E12 | https://developers.google.com/search/docs/appearance/structured-data/local-business | 2026-12-19 | Mark up a real local business with required `name` and `address`; use the most specific subtype; validate | High as official documentation | Google does not guarantee rich results. Required `address` assumes a physical location. Service-area-only address omission is undocumented on this page | Free | Later G03/G04 markup. This packet does not implement schema | Validate markup on a live page. Treat rich-result appearance as optional | verified_source_observation | verified_outcome (official documentation) |
| E13 | https://developers.google.com/search/docs/fundamentals/ai-optimization-guide ; https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality | 2026-12-19 | Apply foundational SEO to Google AI Overviews and AI Mode; keep pages indexed and snippet-eligible; put important facts in text | High as official Google guidance; none as a citation guarantee | Applies to Google Search generative features. Other assistants are separate products. Search Console generative reports were not opened | Free docs; Search Console after verification | E09 / G08 policy baseline | Repeated prompt checks labeled by provider. Search Console generative AI reports after property access | verified_source_observation | verified_outcome (official statement) |
| E14 | https://developers.google.com/search/docs/essentials/spam-policies | 2026-12-19 | Earn editorial links; qualify paid or sponsored links with `nofollow` or `sponsored` | High as official policy | Policy, not a measured ranking effect of `nofollow` | Free | E08 link audits; G06 partnerships | Flag paid ranking links. First-party Search Console links report after access | verified_source_observation | verified_outcome (official policy text) |
| E15 | https://developers.google.com/search/docs/essentials/spam-policies | 2026-12-19 | Use first-party Search Console, Trends, or permitted sources for performance; do not scrape Google results for rank checks without permission | High as official policy constraint | Paid rank/volume APIs were not evaluated. Search Console was not logged into | GSC free after verification. Paid APIs unapproved | E04 later data-source choice; E05/E08 must keep content terms separate from measured rankings | Record whether a later rank source has permission. Do not treat vendor difficulty scores as Google data | verified_source_observation | verified_outcome (official policy text). Free third-party Google volume data: unavailable |
| E16 | https://www.semrush.com/blog/keyword-research/ ; https://www.searchenginejournal.com/how-to-find-the-questions-your-customers-ask-ai-and-your-keyword-tools-miss/ | 2026-12-19 | Collect first-party questions from Search Console, calls, tickets, and forums; treat vendor volume/difficulty as provider-labeled estimates | Medium as documented vendor/practitioner method; low as proof of rankings | Semrush article is self-promotional. SEJ author states volume figures will still be missing. Gemini `webSearchQueries` was not run | GSC and first-party review free after access. Semrush tools paid/freemium | E05 keyword/content-gap work; G05 topic discovery. Seed queries remain hypotheses | Export GSC queries after access. Keep extracted page terms, GSC rows, and vendor volumes in separate columns | vendor_claim | anecdote (vendor/practitioner method) |
| E17 | https://www.semrush.com/blog/link-building/ | 2026-12-19 | Plan earnable links from original assets, digital PR, resource pages, and editorial outreach | Medium as a vendor taxonomy partly aligned with Google policy; low as ranking proof | Backlink Audit/Gap need Semrush data. Guest posts can become link schemes if ranking credit is the purpose. No free third-party backlink index was verified | Outreach labor. Semrush tools paid/freemium | E08 earnable-link planning; G06 partnerships | After approval, inspect first-party links. Do not buy ranking placements | vendor_claim | anecdote (vendor guidance) |
| E18 | https://developers.google.com/search/docs/fundamentals/ai-optimization-guide ; https://www.searchenginejournal.com/google-bing-chatgpt-count-ai-visibility-3-different-ways-none-show-the-prompt/600603/ | 2026-12-19 | Measure Google AI visibility in Search Console; keep Google, Bing, and ChatGPT AI metrics in separate labeled columns | Official Google measurement guidance is high. SEJ metric comparison is medium industry reporting | Live dashboards were not logged into. None of the three products shows the user prompt, per SEJ | First-party reports free after account access | E09 repeatable GEO observation | Archive Search Console exports. Do not merge unlike AI metrics into one KPI | verified_source_observation for Google docs; vendor_claim for SEJ comparison | verified_outcome for official Google report description; anecdote for SEJ product comparison |
| E19 | https://www.reddit.com/r/localseo/ ; https://www.reddit.com/r/bangalore/ ; https://www.reddit.com/r/ZeroWaste/ ; https://www.reddit.com/r/digital_marketing/ ; https://www.reddit.com/r/SEO/ | 2026-12-19 | Read community rules before treating a forum as a distribution or research channel | High for retrieved rule text | Enforcement beyond retrieved posts was not audited. r/SEO bans links and many case studies, which limits public evidence | Free public pages | G06/G07 channel assessment | Re-read rules before any later draft. No posting without approval | verified_source_observation | verified_outcome (retrieved community rules) |
| E20 | https://www.reddit.com/r/bangalore/comments/1gmakyb/what_do_you_all_do_with_your_old_clothes/ | 2026-12-19 | Observe that some Bengaluru residents ask how to dispose of used clothes and name mixed reuse, donation, pickup, and drop-off paths | Medium as a dated 49-comment thread; low as demand measurement | One English thread is not citywide demand. Named organizations, fees, and hours were not verified. One Gudswap mention is a single anecdote | Commenters mention pickup fees; amounts unverified | G04/G05/G06 topic discovery. Seed queries remain hypotheses | Independent verification of named drop-off points. Keyword/volume measurement in a later authorized packet | community_anecdote | anecdote |
| E21 | https://www.reddit.com/r/ZeroWaste/comments/1lwf594/what_to_do_with_clothes_that_are_truly_at_their/ | 2026-12-19 | Separate wearable donation from unwearable textile handling; treat recycling claims as needing validation | Medium as a dated 117-comment thread; low as environmental-impact measurement | US/general audience. Named programs were not audited | Some paid mail-back programs mentioned; prices unchecked | G05 claim validation for damaged-clothing content | Audit named take-back programs before any environmental claim is published | community_anecdote | anecdote |
| E22 | https://www.webmasterworld.com/google/5119213.htm | 2026-12-19 | After a site move, submit a sitemap, check robots, and request indexing | Low to medium as a named forum thread | Site identity redacted. No logs or GSC screenshots. Moderator suggested wrong canonicals. No later success confirmation | unknown | Contrary evidence for E06: technical submission steps can still leave URLs unindexed | On a live property, use URL Inspection and Page indexing rather than assuming sitemap submission restores index | community_anecdote | anecdote |
| E23 | https://www.reddit.com/r/TechSEO/comments/1w87dzd/how_do_you_handle_url_parameters_in_seo_without/ | 2026-12-19 | Use canonicals and Search Console setup for tracking, filter, sort, and session-id parameters | Low: original post only | Comment bodies not retrieved. Self-reported incomplete fix, not crawl-stats | unknown | E06 parameter audits. Official E05/E08 remain the baseline | Crawl-stat and canonical inspection on a live site with parameter URLs | community_anecdote | anecdote |
| E24 | https://www.reddit.com/r/localseo/comments/1wimhwn/buying_fake_google_reviews/ | 2026-12-19 | Do not buy fake GBP reviews | Low to medium: thread with contested comments | No screenshots or GBP IDs. Commenters disagree on enforcement. Official E11 remains the policy baseline | unknown | G04 fake-review exclusion | Policy compliance check. Do not treat anecdotal purges or non-enforcement as measured detection rates | community_anecdote | anecdote |
| E25 | https://www.reddit.com/r/localseo/comments/1yo6vpf/does_anyone_still_geotag_photos_before_uploading/ ; https://searchengineland.com/geotagging-photos-google-business-profile-rank-453525 | 2026-12-19 | Treat GBP photo geotagging as an unsupported ranking tactic | Reddit thread: low to medium anecdote. SEL study: medium vendor/agency report with mixed metrics | No new controlled test in the Reddit thread. SEL sample is US lawn-care; author is an agency founder; raw grids not rerun. Earlier cited tests were not independently fetched | SEL author reports a 10-week test on 27 clients; client cost unknown | G04 myth rejection | Do not recommend geotagging. A later local test would need a control period and published grids | community_anecdote for Reddit; vendor_claim for SEL | anecdote |
| E26 | https://www.reddit.com/r/localseo/comments/1yokgpe/got_hit_by_the_2026_spam_update_on_my_rank_rent/ | 2026-12-19 | Keep location pages only when they have distinct local evidence | Low: self-report; no GSC export | One rank-and-rent operator. Recovery unfinished. Official doorway policy (E29) is the stronger source | unknown | G04 no-doorway constraint | Flag near-duplicate city/service pages in later audits | community_anecdote | anecdote |
| E27 | https://www.reddit.com/r/SEO/comments/1ymtkwg/best_way_to_handle_a_scaled_abused_content_penalty/ ; https://www.reddit.com/r/SEO/comments/1yo73op/search_console_shows_impressions_on_my_blog_posts/ | 2026-12-19 | Avoid scaled AI page production and treat impression-only short-article reports as incomplete | Low to medium failure anecdotes | No screenshots or query exports. Cause of the reported manual action is the operator’s inference. Zero clicks with low impressions can be a position issue | unknown | E07 content-quality checks | Search Console query, position, and manual-action inspection after access | community_anecdote | anecdote |
| E28 | https://www.seroundtable.com/ | 2026-12-19 | Use industry reporting only as a pointer to official update status | Medium that SER published the report; low as independent confirmation of Google’s dashboard | Dashboard not fetched. SER also mentioned a December 8–9 spam-update overlap in a recap; dedicated articles were outside T01’s remaining budget | Free public articles | Audit timing context only | Fetch status.search.google.com before using the completion date in a diagnosis | vendor_claim | anecdote relative to Google’s dashboard; verified_outcome only that SER published the report |
| E29 | https://developers.google.com/search/docs/essentials/spam-policies ; https://developers.google.com/search/docs/fundamentals/ai-optimization-guide | 2026-12-19 | Do not create doorway city/region pages, scaled unoriginal pages, or fan-out variation pages | High as official policy | Detection thresholds unpublished | Free | E06/E07 audits; G04 no-doorway constraint | Flag substantially similar city pages and mass low-value page sets | verified_source_observation | verified_outcome (official policy text) |
| E30 | https://developers.google.com/search/docs/fundamentals/ai-optimization-guide | 2026-12-19 | Do not treat llms.txt, forced chunking, AI-only rewriting, inauthentic mentions, or special schema as Google Search requirements | High as official Google guidance | Applies to Google Search, including generative features. Other services may use llms.txt. Structured data remains useful for rich results | Free | E09 / G08: experimental methods stay labeled experimental | If llms.txt is tested later, measure the target service separately from Google Search | verified_source_observation | verified_outcome (official statement) |
| E31 | https://ahrefs.com/blog/how-to-get-cited-by-chatgpt/ ; https://ahrefs.com/blog/how-stable-are-ai-citations/ ; https://www.reddit.com/r/SEO/comments/1yn71jn/i_asked_chatgpt_for_the_price_on_6_madeup_product/ | 2026-12-19 | For non-Google assistants, keep facts in visible HTML and repeat citation checks over days | Vendor studies: medium method, low causal proof. Reddit ChatGPT test: low–medium unreplicated experiment | Ahrefs samples are vendor-controlled and not rerun. Reddit author limited the test to one account, plan, and day. Pages were `noindex` test pages | Ahrefs products paid. Reddit test used the author’s site and ChatGPT Free | E09 observation design. Does not override Google’s official GEO guidance | Repeat the same prompts across days and providers. Keep citations, mentions, and referral sessions separate | vendor_claim for Ahrefs; community_anecdote for Reddit | anecdote |
| E32 | https://www.reddit.com/r/TechSEO/ | 2026-12-19 | Serving Markdown via content negotiation or `rel="alternate"` for AI fetchers | Medium as a described single-site experiment; low as a general AI-crawler law | One assistant, one account, one day. Pages unlinked and `noindex`. Claude, Perplexity, and Gemini untested. Author says the test says nothing about crawling or citations | Author’s own test site; no cost figure | G08 experimental methods only | Rerun with published logs if a later packet authorizes the experiment. Do not treat HTML preference as a universal fetcher rule | community_anecdote | anecdote (failed experiment under stated limits) |
| E33 | https://www.semrush.com/blog/manufacturing-seo-ai-search/ ; https://www.semrush.com/blog/the-ghost-citations-study/ ; https://ahrefs.com/blog/mention-types-ai-visibility/ | 2026-12-19 | Track citations, brand mentions, and AI referral sessions as separate observations | Medium as vendor datasets with written methods; none as causation | Manufacturing-only Semrush sample. Ghost-citation study used 115 prompts. Ahrefs authors state mentions-cause-visibility is unproven. None rerun | Vendor data; not purchased | E09: citation counts are not lead or traffic proof | Later GEO benchmarks must label estimates separately from observations | vendor_claim | anecdote (vendor studies) |
| E34 | GOALS.md seed-query note; https://www.reddit.com/r/bangalore/ | 2026-12-19 | Keep Gudswap seed queries labeled as hypotheses until demand is measured | Unavailable for volumes, rankings, or Kannada demand | English donation threads only. No Search Console, Trends, or keyword tool | n/a | Prevents invented local demand in later G04/G05 work | Authorized Trends/GSC/keyword collection in a later packet | unavailable | unavailable |
| E35 | https://www.reddit.com/r/TechSEO/ ; https://www.reddit.com/r/localseo/ ; https://www.reddit.com/r/SEO/ ; https://news.ycombinator.com/ | 2026-12-19 | Infer community consensus on crawl, local, content, link, or citation tactics | Unavailable for consensus | Bounded front pages and threads. Reddit comments often missing in T01. Reddit search timed out in T03. HN front page on retrieval day had no on-topic top-30 story | Free | Prevents over-claiming | A later sample would need retrieved thread bodies, contrary cases, and a stated sampling frame | unavailable | unavailable |

---

## 2. Prioritized techniques

Priority is evidence strength plus policy necessity plus later engine usefulness. Ranking-lift is not claimed. Each item has a source and an honest evidence status.

### Documented practices (official guidance or policy)

These are practices Google or retrieved community rules actually document. They are not verified ranking outcomes.

| Priority | Technique | Source | Evidence status | Why this rank |
|---|---|---|---|---|
| P1 | Publish original, people-first, current content; avoid search-engine-first mass production | E02; https://developers.google.com/search/docs/fundamentals/creating-helpful-content | Official guidance. `verified_source_observation`. Ranking effect unmeasured | Strongest official content-quality standard in the sample; applies to E07 and later G05/G08 |
| P2 | Make pages crawlable and understandable: internal links, optional sitemap, robots/`noindex` used for their documented purposes, canonicals or redirects, crawlable links, meaningful status codes | E03–E07; starter guide, robots, sitemaps, canonical, and JavaScript docs | Official guidance. Live audits not run | Official crawl/index surface for later E06 |
| P3 | Keep Business Profile facts accurate: real-world name, eligible address or service area, accurate categories, genuine reviews | E10–E11; GBP help and Maps contribution policy | Official help/policy. Local rank experiment not run | Official local baseline for later G04; paid local rank is documented as unavailable |
| P4 | For Google generative features, keep doing SEO: indexed snippet-eligible pages, important facts in text, Search Console generative reports | E13, E18; AI optimization guide and attribution docs | Official Google guidance. Citation outcomes unmeasured | Official G08/E09 baseline. Google says this is still SEO |
| P5 | Earn editorial links; qualify paid or sponsored links | E14; spam policies | Official policy | Policy-safe link work for later E08/G06 |
| P6 | Diagnose traffic drops with Search Console, and wait until a core update completes plus at least a week | E09; core-update and traffic-drop docs | Official diagnostic method. December 2026 completion date not independently confirmed | Prevents misreading later measurement windows |
| P7 | Use `site:` only as a hint; do not treat it as an index census | E07; `site:` operator docs, with starter-guide first-check pairing | Official limitation | Stops a common audit error |
| P8 | Apply crawl-budget work only to large or rapidly changing sites | E08; crawl-budget guide | Official scope | Avoids unnecessary work on a small site |
| P9 | Optional LocalBusiness markup for a real physical location; do not treat markup as a rich-result guarantee | E12; LocalBusiness structured-data docs | Official documentation | Later G03/G04. Service-area-only markup remains a documentation gap |
| P10 | Read community rules before any distribution draft; do not treat the sampled subreddits as open promotional channels | E19 | Retrieved rule text. `verified_source_observation` | G06/G07 constraint. Not an SEO ranking tactic |
| P11 | Prefer first-party Search Console for Google performance; do not scrape Google SERPs for rank checks without permission | E15; spam policies | Official policy constraint. Free third-party Google volume data unavailable | E04 later data-source constraint |

### Practices with only vendor, community, or mixed support

These may be useful later as *methods to test*. They are not documented Google requirements and not verified outcomes.

| Priority | Technique | Source | Evidence status | Why this rank |
|---|---|---|---|---|
| P12 | Start keyword and content-gap research from first-party questions and Search Console; keep vendor volumes labeled as estimates | E16; Semrush keyword-research article; SEJ customer-questions article | `vendor_claim`. No ranking outcome | Useful E05 method if volumes stay uninvented. Seed queries remain hypotheses (E34) |
| P13 | Plan earnable-link outreach around original assets and editorial relevance | E17; Semrush link-building article, constrained by E14 | `vendor_claim` plus official policy | Policy-aligned planning aid. Paid backlink indexes were not replaced by a verified free source |
| P14 | Keep Google, Bing, and ChatGPT AI metrics separate; repeat citation checks because vendor studies report churn | E18, E31, E33 | Official Google reports plus `vendor_claim` studies | Measurement hygiene for E09. Citation-to-traffic claims remain unproven |
| P15 | Put prices, hours, eligibility, and other important facts in visible text | E13 official Google text guidance; E31 Reddit ChatGPT test and Ahrefs vendor study | Official for Google attribution. Community/vendor for ChatGPT. Unreplicated | Reasonable later content check. ChatGPT result is one small experiment |
| P16 | Collect Bengaluru disposal questions and circular-economy claim risks as editorial research inputs | E20, E21 | `community_anecdote`. Demand unmeasured | Topic discovery only. Not a keyword set |

### Untested hypotheses

These remain hypotheses. They are not recommendations to implement.

| ID | Hypothesis | Why it is untested | What would test it |
|---|---|---|---|
| H01 | Gudswap seed queries (`clothes donation Bangalore`, `old clothes pickup Bengaluru`, `textile recycling Bangalore`, `responsible disposal of damaged clothing`, collection-drive queries) have useful search demand | E34: volumes, rankings, and Kannada demand were not measured | Authorized Trends, Search Console, or keyword collection |
| H02 | English vs Kannada query mix in Bengaluru | r/bangalore allows both languages; only English threads were retrieved | Language-specific demand measurement |
| H03 | Named Bengaluru drop-off points, fees, hours, and acceptance rules mentioned in Reddit threads | Organizations were not independently verified (E20) | Direct source checks in a later authorized packet |
| H04 | One Reddit comment that Gudswap collected clothes and ran an apartment drive | Single anecdote (E20). Operations unverified | Phase B fact baseline |
| H05 | llms.txt or Markdown alternates improve visibility in non-Google assistants | Google Search ignores llms.txt (E30). Markdown test failed for one ChatGPT fetcher (E32). Other assistants untested | Provider-specific fetch logs, labeled experimental |
| H06 | Daily short how-to articles produce qualified clicks | One r/SEO report showed impressions and zero clicks (E27) | Search Console queries, positions, and clicks after publication |
| H07 | Smaller-brand long-tail qualifiers improve AI mentions | Semrush vendor hypothesis recorded in T03 F30; not independently rerun | Repeated prompt observation with false-qualifier checks |
| H08 | Schema markup increases ChatGPT citations | Ahrefs vendor study: +2.2% and not statistically significant in their window. Reddit test: markup-only prices unused. Google: schema not required for generative AI | Repeatable multi-provider observation; visible-text control |
| H09 | Off-site mentions cause AI brand visibility | Ahrefs correlation study; authors say causation is unproven (E33). Google forbids inauthentic mentions (E30) | Observation only. No mention-seeding |
| H10 | A citation, mention, or AI recommendation predicts referral traffic or leads | Semrush manufacturing study claimed citations did not cleanly predict traffic (E33). One SaaS anecdote claimed Google and ChatGPT diverged | Separate citation, mention, referral, and lead columns |

---

## 3. Documented practices versus untested hypotheses

| Class | What belongs here | What does not belong here |
|---|---|---|
| Documented practice | Official Google crawl, content, spam, local, and AI-search guidance; retrieved community rules | Any claimed ranking, traffic, or citation lift |
| Vendor or practitioner method | Semrush/SEJ/Ahrefs workflows and studies, labeled as vendor claims | Treating Domain Rating, Authority Score, keyword difficulty, or AI visibility scores as Google metrics |
| Community anecdote | Dated self-reports and unreplicated experiments, including failures | Community consensus, verified enforcement, or verified demand |
| Untested hypothesis | Seed queries, language demand, unverified operations, experimental GEO files, causal mention/citation claims | A prioritized implementation item |

Official documents can be followed as *policy and process*. They still do not guarantee indexing, ranking, rich results, or citations. Community and vendor sources can generate test ideas. They cannot close those guarantees.

---

## 4. Rejected myths or tactics

These rejections come from retrieved official sources, retrieved community rules, or weak/failed evidence. They are not a community vote.

### Official policy or guidance rejections

| Tactic or myth | Source | Evidence status |
|---|---|---|
| Meta keywords as a Google ranking input | SEO Starter Guide, T01 F06 | Official rejection |
| Keyword stuffing | Starter guide and spam policies, T01 F06/F08 | Official prohibition |
| Magic word count | Starter guide T01 F06; helpful-content docs T03 F02 | Official rejection |
| Treating E-E-A-T as a named ranking factor | Starter guide, T01 F06 | Official rejection |
| Duplicate-URL “penalty” panic | Starter guide, T01 F05 | Official: inefficient, not a manual action. Copying others’ content is different |
| robots.txt as a hide-from-Search or canonicalization method | robots intro T01 F15; canonical docs T01 F19 | Official rejection |
| Sitemap as an index switch, or omitting a URL from a sitemap to keep it out of Google | Sitemaps overview, T01 F18 | Official rejection |
| Using `noindex` as a crawl-budget saver on large sites | Crawl-budget guide, T01 F20 | Official warning: `noindex` still consumes crawl |
| Doorway city/region pages and city-list keyword stuffing | Spam policies, T01 F09 and T02 F05 | Official spam examples |
| Scaled unoriginal, scraped, or unoriginal AI page sets, including fan-out page farms | Spam policies; AI optimization guide T03 F03 | Official prohibition |
| Unqualified paid ranking links, link exchanges for ranking, and advertorials that pass ranking credit | Spam policies, T01 F12 and T03 F04 | Official prohibition |
| Cloaking, sneaky redirects, hidden text | Spam policies, T01 F08 | Official prohibition |
| Scraping Google results for rank checks without permission | Spam policies, T01 F10 and T03 F04/F31 | Official prohibition |
| Buying or paying for local rank | GBP help, T02 F01 | Official: no paid local-rank path |
| Keyword-stuffed Business Profile names or categories used only as keywords | GBP guidelines, T02 F02 | Official prohibition |
| Fabricated or ineligible virtual addresses | GBP guidelines, T02 F02 | Official prohibition |
| Fake, paid, incentivized, or selectively solicited reviews | Maps contribution policy, T02 F03 | Official prohibition |
| Treating LocalBusiness markup as a rich-result or ranking guarantee | LocalBusiness docs, T02 F04 | Official: rich results not guaranteed |
| llms.txt, forced chunking, AI-only rewriting, inauthentic mentions, or special schema as Google Search requirements | AI optimization guide, T03 F05 | Official: not needed for Google Search generative features |
| Indexing or first-place ranking as a guaranteed result of following the starter guide | Starter guide, T01 F02 | Official: no guarantee |

### Community-rule rejections

| Tactic | Source | Evidence status |
|---|---|---|
| Using r/localseo, r/bangalore, r/ZeroWaste, r/digital_marketing, or r/SEO as unrestricted promotional or backlink channels | T02 F06/F12/F15/F17; T03 r/SEO rules | Retrieved rule text |
| Using r/ZeroWaste for surveys, market research, or product promotion | T02 F15 and moderator sticky | Retrieved rule and sticky text |
| Treating r/bangalore promotional posts as durable public Q&A | T02 F12/F14 | Rules plus a retrieved low-effort removal |

### Weak, mixed, or failed evidence (unsupported as tactics)

| Tactic | Source | Evidence status |
|---|---|---|
| Geotagging GBP photos as a reliable ranking tactic | T02 F08 Reddit anecdote; T02 F09 SEL vendor study with mixed/negative metrics | Unsupported. SEL study not independently rerun |
| Near-duplicate service+city pages | Official doorway policy plus T02 F10 unfinished recovery anecdote | Official rejection; community failure is anecdote |
| Buying fake reviews because competitors appear unpunished | Official prohibition plus contested T02 F07 anecdotes | Official prohibition stands. Enforcement anecdotes conflict |
| Daily short articles as proof of helpful-content success | T03 F11 impressions-without-clicks anecdote | Anecdote only |
| Scaled AI publishing | Official scaled-content policy plus T03 F12 self-reported manual action | Official prohibition; recovery anecdote unverified |
| Buying a placement because an assistant currently cites the page | T03 F16 hypothetical thread; T03 F22 citation-churn vendor study; spam policies | Policy risk plus unstable-citation evidence |
| Treating a one-day citation check as a GEO result | T03 F20 metric mismatch; T03 F22 vendor churn study | Measurement rejection |
| Treating vendor Domain Rating, Authority Score, keyword difficulty, or AI visibility scores as Google metrics | T03 vendor articles | Vendor metrics only |
| Treating self-promotional vendor case studies as proof of traffic or citation gains | T03 method note | Vendor claims, not proof |
| Treating Gudswap seed queries as verified keywords or volumes | T02 F18 | Unavailable; remain hypotheses |
| Treating one Gudswap Reddit mention as verified operations or demand | T02 F13 | Anecdote |
| Serving Markdown to AI fetchers as a proven visibility tactic | T01 F23 failed ChatGPT experiment | Anecdote; Google Search docs in T03 say special Markdown is not needed for Google Search |

Markdown-for-AI and llms.txt are rejected as *Google Search requirements*. They remain experimental for other services, with contrary anecdotes already on record.

---

## 5. Access blockers and missing evidence

| Blocker or gap | What was tried in A3 | Status |
|---|---|---|
| old.reddit.com thread mirrors | Fetched in T01, T02, and T03 | HTTP 403 |
| T01 Reddit comment bodies | www.reddit.com thread fetches | Original posts returned; comments omitted. Snippet comments were not used as findings |
| T03 Reddit search | HTML/JSON search for helpful-content, backlink, and keyword-research queries | Timeout. Keyword-research community threads not systematically sampled |
| Search Status Dashboard | T01 used Search Engine Roundtable; T03 noted the same gap | December 2026 core-update completion not independently confirmed |
| Search Console, Bing Webmaster, ChatGPT Business Hub, live GBP | Not logged into | First-party performance, AI reports, and listing state unavailable |
| Google Trends, Ads, keyword tools | Not used | Seed-query volumes and Kannada demand unavailable |
| Live URL Inspection, `site:` queries, crawl stats, CWV/CrUX | Not run | Technical outcomes unmeasured. T03 recorded CWV/CrUX as outside that packet |
| Free policy-safe Google rank and volume data | Spam-policy constraint plus no paid APIs | Unavailable in this sample. Absence is not a complete market survey |
| Free third-party backlink index | Sampled vendor workflows | Unavailable in this sample. Search Console links report not opened |
| Independent verification of Bengaluru organizations, fees, hours, drop-off rules | Reddit threads only | Unverified |
| Gudswap operations, Instagram, pickup eligibility | One Reddit mention | Unverified; Phase B fact work |
| Multi-provider GEO citation logs | Vendor studies and one ChatGPT community test | No engine-run prompt benchmark |
| Local pack / map monitoring | T03 left this A2 gap uninvestigated except a Google note that Business Profile can feed local AI answers | Still open |
| Community consensus | Bounded samples; disagreement recorded in T02 F11 and T03 F13 | Not established |

Optional omissions that remain justified: paid APIs were unapproved; SERP crawling is policy-restricted; posting and account creation were out of scope.

---

## 6. Community consensus

No community consensus is claimed for crawl tactics, local SEO tactics, Bengaluru clothes-donation demand, circular-economy marketing, helpful-content production, link outreach, or AI citation tactics.

The retrieved samples are small, rule-limited, and mixed:

- T01: r/TechSEO front page, one experiment post, one question without comments, WebmasterWorld listing plus one thread.
- T02: four subreddit front pages and a bounded thread set; practitioners disagreed on reviews, location pages, schema, and AI tactics; the year-end r/localseo poster reported months with no ranking movement.
- T03: r/SEO threads with conflicting AI-content anecdotes; HN front page on 2026-12-19 had no on-topic top-30 story.

Where commenters disagreed, the disagreement is left unresolved.

---

## Applicability to named goals

| Goal | What this synthesis supports | What remains unmeasured |
|---|---|---|
| E02 | Dated official, community, and industry records with claim tags, including failures, blockers, and rejected tactics | Broader community sample; Reddit search completeness; independent case verification |
| E04 | Evidence constraints for later capability choices: official audit surface, first-party Search Console, no permissionless Google SERP scraping, vendor metrics labeled as estimates, experimental GEO methods kept separate from Google requirements. This file is not the A5 capability matrix | Tool selection, buy/reuse/build decisions, and the capability matrix itself (A5) |

Later G04–G08 work may use the local, content, channel, and GEO rows as research inputs. Those rows do not authorize Gudswap changes from this repository.

---

## Limitations

- All cited retrieval dates are 2026-12-19. This packet did not re-fetch sources.
- Partial `status_claimed: PASS` values were ignored.
- No live ranking, crawl, citation, listing, or Search Console measurement was available to reconcile.
- Vendor statistics were not recomputed.
- Community experiments were not rerun.
- T03 cited some Semrush/SEJ article URLs beyond the 12-URL extra-source list, classified by that worker as required-host investigations.
- T01 excluded one post-cap Reddit sitemap thread from findings; it is also unused here.
- This file does not implement tools, edit workflow state, or analyze commercial platform features.

## Checks actually run in this packet

- Read the A3-T04 packet, A3 prompt, GOALS.md E02/E04, RESULT-TEMPLATE.md, and the six partial artifacts.
- Reconciled result YAML claims against the partial finding records and cited URLs.
- Wrote only `research/community/findings.md` and `research/community/A3-T04.result.yaml`.
