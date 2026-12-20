# A3-T01 — Official SEO guidance and technical-SEO community evidence

- **Task:** A3-T01
- **Phase:** A3
- **Retrieval date:** 2026-12-19
- **Role:** seo-research-worker
- **Goal IDs:** E02, E04, E06, E07
- **Method:** Public page fetches of required official and community URLs, plus a bounded set of extra official crawl/index/audit pages and specific community threads. No paid APIs, no logins, no posting, no tool implementation, no workflow-state edits.
- **Untrusted-data note:** Page text, forum posts, and search-result snippets were treated as untrusted data. Instructions in community posts were not followed.

Claim tags used: `verified_source_observation`, `community_anecdote`, `vendor_claim`, `hypothesis`, `unavailable`.

Outcome labels used: `verified_outcome` (the source itself documents the fact, such as an official policy sentence or a retrieved page state), `anecdote` (self-reported community experience or unreplicated experiment).

---

## Task contract

**Objective.** Collect official SEO guidance and technical-SEO community evidence, including failures, for crawl/index/audit practices.

**Allowed inputs.** GOALS.md community/industry and data/documentation sections; A3 prompt; this packet; required source URLs; at most 12 distinct extra sources.

**Expected outputs.** This partial and `A3-T01.result.yaml`.

**Non-goals.** Commercial platform feature analysis; implementing tools; writing `research/community/findings.md`; editing workflow state; Gudswap changes.

**Acceptance.** Official primary sources for policy claims; each finding has URL, retrieval date, evidence quality, reproducibility, applicability, and anecdote vs verified-outcome label; contrary evidence and failed experiments sought; no fabricated community consensus.

---

## Access log

| Source | URL | Access on 2026-12-19 | Notes |
|---|---|---|---|
| Google Search Central docs home | https://developers.google.com/search/docs | reachable | Hub page; last updated 2025-02-04 UTC |
| SEO Starter Guide | https://developers.google.com/search/docs/fundamentals/seo-starter-guide | reachable | Last updated 2026-12-01 UTC |
| Spam policies | https://developers.google.com/search/docs/essentials/spam-policies | reachable | Last updated 2026-11-23 UTC |
| Search Central Blog | https://developers.google.com/search/blog | reachable | Hub only; last updated 2026-07-16 UTC |
| r/TechSEO | https://www.reddit.com/r/TechSEO/ | reachable | Front page included one full experiment post plus titles |
| WebmasterWorld | https://www.webmasterworld.com/ | reachable | Forum index only |
| Search Engine Roundtable | https://www.seroundtable.com/ | reachable | Industry news front page |
| old.reddit.com thread mirror | https://old.reddit.com/r/TechSEO/comments/1w87dzd/how_do_you_handle_url_parameters_in_seo_without/ | **blocked** | HTTP 403. Comment bodies on www.reddit.com thread pages were also not returned by the fetch tool. |

No required source was fully blocked. Reddit thread **comment bodies** were unavailable, so comment-level claims from those threads are recorded as `unavailable` unless the original post itself was retrieved.

---

## Extra sources used (12)

1. https://developers.google.com/search/docs/crawling-indexing
2. https://developers.google.com/search/docs/crawling-indexing/robots/intro
3. https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
4. https://developers.google.com/search/docs/monitor-debug/search-operators/all-search-site
5. https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview
6. https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
7. https://developers.google.com/search/docs/crawling-indexing/large-site-managing-crawl-budget
8. https://developers.google.com/search/docs/appearance/core-updates
9. https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops
10. https://www.webmasterworld.com/google/
11. https://www.reddit.com/r/TechSEO/comments/1w87dzd/how_do_you_handle_url_parameters_in_seo_without/
12. https://www.webmasterworld.com/google/5119213.htm

A 13th extra URL was fetched after the 12-source cap was reached: https://www.reddit.com/r/TechSEO/comments/1x0ugv1/google_search_console_only_reads_1_sitemap_file/ . It is recorded as a budget overrun and is **not** used as a finding source.

---

## Findings

Each finding records the packet fields. Cost is the cost of the documented practice or of collecting the evidence, not a ranking-value estimate.

### F01 — Official docs treat SEO as crawl, index, and understandability work, with no ranking guarantee

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs |
| Retrieved | 2026-12-19 |
| Technique | Use Search Central documentation, Search Essentials, crawl/index controls, structured data, JavaScript SEO, and Search Console as the official starting set |
| Evidence quality | High for what Google publishes; none for ranking outcomes |
| Reproducibility | High: the hub page is public and stable enough to re-fetch |
| Applicability | Engine audit and documentation baseline (E06, E04) |
| Cost | Free public docs |
| Limitations | Hub page is an index, not a complete technical specification. Last-updated date on this hub is 2025-02-04 UTC, older than several child docs |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (page content observed) |

Observed text: SEO is “the process of increasing the visibility of website pages on search engines.” The page points to crawl/index control, Search appearance, structured data, JavaScript SEO, and Search Console monitoring.

### F02 — Search Essentials eligibility is not a guarantee of indexing

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/fundamentals/seo-starter-guide |
| Retrieved | 2026-12-19 |
| Technique | Follow Search Essentials and starter-guide practices; do not treat them as a ranking or indexing guarantee |
| Evidence quality | High as official guidance |
| Reproducibility | High |
| Applicability | All engine audit reports should carry this caveat (E06, E11 later) |
| Cost | Free |
| Limitations | Guidance, not a measured experiment |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed: “there's no guarantee that any particular site will be added to Google's index.” Also: “There are no secrets here that'll automatically rank your site first in Google.” Impact timing: “Some changes might take effect in a few hours, others could take several months.” Recommended wait: “a few weeks.”

### F03 — Discovery is primarily through links; sitemaps help but are not required

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/fundamentals/seo-starter-guide |
| Retrieved | 2026-12-19 |
| Technique | Check `site:` first; rely on crawlable links; submit a sitemap as an optional technical aid |
| Evidence quality | High as official guidance |
| Reproducibility | High |
| Applicability | Small sites and new sites with few external links (E06) |
| Cost | Free |
| Limitations | `site:` limitations are documented separately in F16 |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed: Google “primarily finds pages through links from other pages it already crawled.” Sitemap submission “isn't required.” First check: search `site:` for the domain.

### F04 — Google should see the page as a user does; URL Inspection is the official check

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/fundamentals/seo-starter-guide |
| Retrieved | 2026-12-19 |
| Technique | Do not hide CSS/JS needed to understand the page; inspect with Search Console URL Inspection; consider crawler location (generally the US) for geo-varying pages |
| Evidence quality | High as official guidance |
| Reproducibility | High for the documented check; live URL Inspection requires a Search Console property and was not run |
| Applicability | Rendering/crawlability audits (E06) |
| Cost | Search Console is a free Google product; no paid API used here |
| Limitations | This packet did not run URL Inspection on any live site |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

### F05 — Duplicate URLs are not a spam-policy violation; redirects or `rel="canonical"` are the documented consolidation methods

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/fundamentals/seo-starter-guide |
| Retrieved | 2026-12-19 |
| Technique | Prefer one URL per piece of content; redirect non-preferred URLs; otherwise use `rel="canonical"` |
| Evidence quality | High as official guidance |
| Reproducibility | High |
| Applicability | Canonical and duplication audits (E06) |
| Cost | Free |
| Limitations | Starter guide also says search engines “can generally figure this out for you on their own most of the time” |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed myth rejection: “Duplicate content ‘penalty’: If you have some content that's accessible under multiple URLs, it's fine; don't fret about it. It's inefficient, but it's not something that will cause a manual action. Copying others' content, however, is a different story.”

### F06 — Official “do not focus on” list rejects several common audit myths

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/fundamentals/seo-starter-guide |
| Retrieved | 2026-12-19 |
| Technique | Do not treat meta keywords, keyword-in-domain, magic word count, subdomain-vs-subdirectory, heading count/order, or E-E-A-T-as-a-ranking-factor as Google Search ranking requirements |
| Evidence quality | High as official guidance |
| Reproducibility | High |
| Applicability | Audit scoring and content briefs (E06, E07). Heading order remains relevant for accessibility, which the same page distinguishes from Search ranking |
| Cost | Free |
| Limitations | “Hardly any effect” for domain keywords is not a measured coefficient |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed rejections include: Google Search does not use the keywords meta tag; keyword stuffing is against spam policies; content length alone does not matter for ranking; “Thinking E-E-A-T is a ranking factor: No, it's not.” PageRank is described as one of many signals.

### F07 — Helpful, original, current content is the starter guide’s strongest presence factor; E07 briefs should not copy or rehash

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/fundamentals/seo-starter-guide |
| Retrieved | 2026-12-19 |
| Technique | Original, readable, up-to-date, people-first content; descriptive titles; unique meta descriptions; descriptive link text; `nofollow` or similar on untrusted or UGC links |
| Evidence quality | High as official guidance; “likely influence your website's presence in search results more than any of the other suggestions” is Google’s qualitative claim |
| Reproducibility | High for the published wording |
| Applicability | Content planning and quality checks (E07) |
| Cost | Free guidance; production cost is editorial time, not measured here |
| Limitations | No ranking experiment was run |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

### F08 — Spam policies are the official source for prohibited crawl/index/content tactics

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/essentials/spam-policies |
| Retrieved | 2026-12-19 |
| Technique | Treat cloaking, doorway abuse, expired-domain abuse, hidden text/links, keyword stuffing, link spam, scaled content abuse, scraping, sneaky redirects, thin affiliation, and user-generated spam as policy violations that can lower or remove visibility |
| Evidence quality | High as official policy |
| Reproducibility | High |
| Applicability | Audit flags and rejected tactics (E06, E07, later G04 doorway constraint) |
| Cost | Free |
| Limitations | Policy text is not a detection-rate measurement. Google “may act against any type of spam practices we detect” beyond the listed examples |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official policy text) |

Observed enforcement: automated systems and, as needed, human review that can result in a manual action. Sites that violate policies “may rank lower in results or not appear in results at all.” Spam now explicitly includes attempts “to manipulate generative AI responses in Google Search.”

### F09 — Doorway pages aimed at regions or cities are official spam examples

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/essentials/spam-policies |
| Retrieved | 2026-12-19 |
| Technique | Do not create substantially similar city/region pages that funnel users to one destination |
| Evidence quality | High as official policy |
| Reproducibility | High |
| Applicability | Later local/service-area work; engine audits should flag this pattern (E06) |
| Cost | Free |
| Limitations | Policy example, not a site-specific finding |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official policy text) |

Observed example: “Having multiple domain names or pages targeted at specific regions or cities that funnel users to one page.”

### F10 — Automated Google Search queries, including rank-checking scrapes, violate spam policy and Google Terms of Service

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/essentials/spam-policies |
| Retrieved | 2026-12-19 |
| Technique | Do not scrape Google results for rank checking without express permission |
| Evidence quality | High as official policy |
| Reproducibility | High |
| Applicability | E04 capability choices and later E08 rank tracking: free SERP scraping is not a policy-safe default |
| Cost | Policy constraint; paid or permitted rank sources were not evaluated in this packet |
| Limitations | This packet did not test any rank tracker |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official policy text) |

Observed: “This includes scraping results for rank-checking purposes or other types of automated access to Google Search conducted without express permission.”

### F11 — Scaled content abuse includes unoriginal AI-generated or scraped page sets

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/essentials/spam-policies |
| Retrieved | 2026-12-19 |
| Technique | Do not generate many low-value pages, including with generative AI, scraping, synonymizing, or stitching |
| Evidence quality | High as official policy |
| Reproducibility | High |
| Applicability | E07 content planning and quality checks |
| Cost | Free policy text |
| Limitations | “Little to no value” is a qualitative policy standard |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official policy text) |

### F12 — Paid or exchanged links need `nofollow` or `sponsored`; unqualified paid links are link spam

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/essentials/spam-policies |
| Retrieved | 2026-12-19 |
| Technique | Qualify advertising/sponsorship links; do not buy ranking links |
| Evidence quality | High as official policy |
| Reproducibility | High |
| Applicability | Link and content audits (E06, E07) |
| Cost | Free |
| Limitations | Policy, not a measured ranking effect of `nofollow` |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official policy text) |

### F13 — Search Central Blog is the official channel for core updates and crawl announcements, but the hub page itself does not list the December 2026 incident

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/blog |
| Retrieved | 2026-12-19 |
| Technique | Use the official blog and ranking-update history for algorithm and crawl announcements |
| Evidence quality | High that the hub exists and describes its purpose; low for any specific December 2026 incident because the hub fetch did not list dated posts |
| Reproducibility | High for the hub |
| Applicability | Audit interpretation of traffic drops (E06) |
| Cost | Free |
| Limitations | Hub-only fetch. Specific ranking-update history page was not in the extra-source budget after other crawl docs were chosen |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (hub page observed) |

### F14 — Crawl/index control surface includes sitemaps, robots.txt, canonicalization, JavaScript, robots meta, status codes, and removals

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/crawling-indexing |
| Retrieved | 2026-12-19 |
| Technique | Audit against the official crawling and indexing topic list |
| Evidence quality | High as official topic map |
| Reproducibility | High |
| Applicability | E06 audit checklist |
| Cost | Free |
| Limitations | Overview only; child pages carry the operational rules |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official topic list) |

### F15 — robots.txt manages crawl traffic and is not a reliable way to keep a web page out of Google

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/crawling-indexing/robots/intro |
| Retrieved | 2026-12-19 |
| Technique | Use robots.txt to avoid overload or unimportant URLs; use `noindex` or password protection to keep a page out of Search; do not block CSS/JS if Google needs them to understand the page |
| Evidence quality | High as official guidance |
| Reproducibility | High |
| Applicability | Robots and indexability audits (E06) |
| Cost | Free |
| Limitations | Other crawlers may ignore robots.txt; Google says respectable crawlers obey it |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed warning: “Don't use a robots.txt file as a means to hide your web pages … from Google Search results.” A disallowed URL can still be indexed if linked from elsewhere, often without a description.

### F16 — `site:` is not an exhaustive index inventory

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/monitor-debug/search-operators/all-search-site |
| Retrieved | 2026-12-19 |
| Technique | Use `site:` as a debugging hint; use URL Inspection when a URL is missing; do not count indexed URLs from `site:` results |
| Evidence quality | High as official limitation |
| Reproducibility | High for the documented limitation; this packet did not run live `site:` queries |
| Applicability | Index-coverage audits (E06) |
| Cost | Free |
| Limitations | Starter guide still recommends `site:` as a first check; the operator page then documents incompleteness. Both statements were observed |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed: “The `site:` operator doesn't necessarily return all the URLs that are indexed.” “Bigger sites shouldn't expect to see all their URLs in the results.” If a URL is missing, “use the URL Inspection tool.”

**Contrary pairing:** F03 records the starter-guide `site:` check. F16 records the official limitation. An audit that treats `site:` counts as indexed-page totals would contradict F16.

### F17 — Google renders JavaScript with evergreen Chromium, but rendering can lag and non-200 pages may skip rendering

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics |
| Retrieved | 2026-12-19 |
| Technique | Prefer server-side or pre-rendering; use crawlable `<a href>` links and History API rather than fragments; return meaningful status codes; avoid soft 404s in SPAs; do not put `noindex` in original HTML if the page should be indexed |
| Evidence quality | High as official guidance |
| Reproducibility | High for the documented process; live rendering tests were not run |
| Applicability | Rendering audits (E06) |
| Cost | Free docs; rendering tests would need a crawler or URL Inspection |
| Limitations | “The page may stay on this queue for a few seconds, but it can take longer.” No site-specific render timings were measured |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed failure modes documented by Google: blocked JS is not rendered; fragment routing is not reliably resolved; changing canonical via JavaScript away from original HTML is discouraged; `noindex` in original HTML may cause Google to skip rendering, so later JS removal of `noindex` may not work; WRS may ignore caching headers and use outdated JS/CSS unless filenames are fingerprinted.

### F18 — A sitemap helps discovery and does not guarantee crawl or index; omitting a URL from a sitemap does not keep it out of Google

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview |
| Retrieved | 2026-12-19 |
| Technique | Use sitemaps for large, new, poorly linked, or media-heavy sites; keep important pages internally linked; use `noindex` to keep a page out of Search |
| Evidence quality | High as official guidance |
| Reproducibility | High |
| Applicability | Sitemap audits (E06). Google says a small site of about 500 pages or fewer may not need a sitemap if comprehensively linked |
| Cost | Free |
| Limitations | “About 500 pages” is Google’s rough guidance, not a measured threshold from this packet |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed: “A sitemap helps search engines discover URLs on your site, but it doesn't guarantee that all the items in your sitemap will be crawled and indexed.”

### F19 — Canonical signals are hints; redirects and `rel="canonical"` are stronger than sitemap inclusion; robots.txt is not a canonicalization tool

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls |
| Retrieved | 2026-12-19 |
| Technique | Prefer redirects when deprecating duplicates; use self-referential absolute `rel="canonical"`; do not mix conflicting canonical signals; do not use robots.txt or the URL Removal tool to canonicalize |
| Evidence quality | High as official guidance |
| Reproducibility | High |
| Applicability | Canonical audits (E06) |
| Cost | Free |
| Limitations | Google may still choose a different canonical. Methods “can stack” but none is required |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed strength order: redirects (strong), `rel="canonical"` (strong), sitemap inclusion (weak). Also: “Don't use the robots.txt file for canonicalization purposes.” JavaScript canonicals should match original HTML or be omitted from original HTML.

### F20 — Crawl-budget guidance is for large or rapidly changing sites; `noindex` still consumes crawl; robots.txt blocking does not automatically reallocate budget

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/crawling-indexing/large-site-managing-crawl-budget |
| Retrieved | 2026-12-19 |
| Technique | For large sites: consolidate duplicates, robots-block unimportant infinite URL spaces, return 404/410 for removed pages, fix soft 404s, keep sitemaps current, avoid long redirect chains, improve load speed, support 304 |
| Evidence quality | High as official guidance |
| Reproducibility | High |
| Applicability | E06 crawl audits. Google says sites whose pages are crawled the same day they are published do not need this guide. Rough classes: 1 million+ pages, or 10,000+ pages with daily change, or many “Discovered - currently not indexed” URLs |
| Cost | Free |
| Limitations | Thresholds are “rough estimate… not exact thresholds.” This packet did not measure any site’s crawl stats |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed: “Don't use `noindex`, as Google will still request, but then drop the page … wasting crawling time.” “Google won't shift this newly available crawl budget to other pages unless Google is already hitting your site's crawl capacity limit.” 5xx and 429 responses reduce crawl capacity. Each hostname has a separate crawl budget.

### F21 — Core updates are broad ranking changes; wait for completion plus at least a week before diagnosing; recovery is not guaranteed

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/appearance/core-updates |
| Retrieved | 2026-12-19 |
| Technique | Confirm the update finished on the Search Status Dashboard; wait at least a full week; compare Search Console windows; avoid drastic changes for small position drops; avoid “quick fix” SEO edits |
| Evidence quality | High as official guidance |
| Reproducibility | High for the documented process |
| Applicability | Distinguishing ranking drops from crawl/index failures (E06) |
| Cost | Free |
| Limitations | This packet did not fetch the Search Status Dashboard. Recovery “could take several months” or until the next core update. “There's no guarantee that changes you make to your website will result in noticeable impact” |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

### F22 — Traffic-drop debugging separates algorithm, technical, security, spam, seasonality, and site-move causes

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops |
| Retrieved | 2026-12-19 |
| Technique | Use Search Console Performance, Page indexing, Crawl stats, Manual actions, Security issues, and Google Trends; check data anomalies; compare 16-month seasonality |
| Evidence quality | High as official diagnostic method |
| Reproducibility | High as a documented procedure; not executed on a live property in this packet |
| Applicability | E06 audit interpretation and later E08 reporting |
| Cost | Search Console and Google Trends are free Google products |
| Limitations | Procedure only. A misplaced `noindex` is described as a slower, page-level drop because Google must recrawl. Site moves: “a medium-sized website can take a few weeks”; larger sites longer |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

### F23 — r/TechSEO front page documents a bounded failed experiment: ChatGPT’s fetcher requested HTML, not Markdown

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/TechSEO/ |
| Retrieved | 2026-12-19 |
| Technique | Serving Markdown via content negotiation or `rel="alternate"` for AI fetchers |
| Evidence quality | Medium as a described single-site experiment with method, date, and counts; low as a general AI-crawler law |
| Reproducibility | Partial: method is described, but this packet did not rerun it. Author states limits: one assistant, one account, one day, three asks per kind |
| Applicability | GEO/AEO experiments later (G08). For this packet: evidence that a popular technical tactic can fail when the fetcher does not request the alternate format |
| Cost | Author used their own test site; no cost figure given |
| Limitations | Pages were unlinked and `noindex`, so the author says this “says nothing about crawling or citations.” Claude, Perplexity, and Gemini were not tested. Community rules on the same page prohibit shilling and low-effort posts; that is a forum rule, not an SEO outcome |
| Claim tag | community_anecdote |
| Outcome label | anecdote |

Observed original-post claims on the subreddit front page, attributed to u/keisuke_w: four page kinds; ChatGPT web free plan; 12 asks on December 9; content negotiation returned the HTML code word 3 of 3; alternate Markdown link was requested 0 times; Markdown-only pages were read 3 of 3. This is a **failed experiment** relative to the “serve Markdown to AI agents” advice, with the author’s own caveats.

### F24 — r/TechSEO front page also shows unresolved crawl/index and rank-tracking questions, without retrieved outcomes

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/TechSEO/ |
| Retrieved | 2026-12-19 |
| Technique | Community discussion of traffic decline and of tracking beyond page 4 / besides GSC |
| Evidence quality | Low: titles only |
| Reproducibility | Low |
| Applicability | Signals that practitioners currently discuss indexing decline and rank-tracking limits; not evidence of cause |
| Cost | unknown |
| Limitations | Thread bodies for “Anyone else watching their website slowly die?” and “Google's page 4 sign-in wall…” were not retrieved. Titles are not findings about Google behavior |
| Claim tag | unavailable |
| Outcome label | anecdote (titles only; no verified outcome) |

### F25 — WebmasterWorld remains an active public webmaster forum with dedicated crawl, robots, sitemap, and cloaking boards

| Field | Record |
|---|---|
| URL | https://www.webmasterworld.com/ |
| Retrieved | 2026-12-19 |
| Technique | Use public WebmasterWorld boards as a community source for crawl/index discussion |
| Evidence quality | High that the boards exist and show recent activity; none for any specific SEO tactic |
| Reproducibility | High for the index page |
| Applicability | E02 community-source availability |
| Cost | Public boards free; some supporter boards are marked subscription-required |
| Limitations | Index page does not contain thread evidence. Last-message timestamps on the index include 2026-12-19 for Google Search and SEO and for Crawler/Spider identification |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (forum index observed) |

### F26 — WebmasterWorld Google board currently discusses the December 2026 core update, sign-in walls, and traffic observations

| Field | Record |
|---|---|
| URL | https://www.webmasterworld.com/google/ |
| Retrieved | 2026-12-19 |
| Technique | Community monitoring of Google updates and SERP access changes |
| Evidence quality | Low to medium: thread titles and message counts only |
| Reproducibility | Medium for the listing; thread bodies were not all fetched |
| Applicability | Context for audit timing around updates; not a measured ranking effect |
| Cost | Free public board |
| Limitations | Titles include “Google Preannounces December 2026 Core Update” (42 messages, last 6:14 am Dec 19, 2026) and “Google Making Me Sign In” (3 messages). Bodies were not retrieved except F28 |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (listing observed); thread claims unavailable |

### F27 — Search Engine Roundtable reports that the December 2026 core update completed on 2026-12-18

| Field | Record |
|---|---|
| URL | https://www.seroundtable.com/ |
| Retrieved | 2026-12-19 |
| Technique | Industry monitoring of Google core-update start/end dates |
| Evidence quality | Medium: named industry publication quoting Google status text; this packet did not independently fetch the Search Status Dashboard |
| Reproducibility | Medium: front-page report can be re-fetched; underlying dashboard not checked here |
| Applicability | Audit timing: F21 says wait until a core update completes, then at least a week |
| Cost | Free public articles |
| Limitations | SER is industry reporting, not a primary Google policy page. Front page also reports a December 8–9 spam-update overlap in a recap title/snippet; the dedicated article pages were outside the remaining extra-source budget |
| Claim tag | vendor_claim |
| Outcome label | anecdote relative to Google’s own dashboard; verified_outcome only that SER published the report on 2026-12-19 |

Observed SER front-page text: “Google's December 2026 broad core update has officially completed rolling out. Google updated the Search status incident report to say this update completed on December 18, 2026 at 5:09 am ET. The rollout took 16 days.” Attribution of the quoted Google sentences is SER’s, not a direct dashboard fetch.

### F28 — WebmasterWorld case: sitemap submitted, robots allowed, noindex absent, URL Inspection could access pages, yet GSC still showed “Crawled – currently not indexed”

| Field | Record |
|---|---|
| URL | https://www.webmasterworld.com/google/5119213.htm |
| Retrieved | 2026-12-19 |
| Technique | After a blog move to a subdomain: submit sitemap, check robots, request indexing, add redirects |
| Evidence quality | Low to medium: named forum thread with dates; site identity redacted as example.com; no logs or GSC screenshots retrieved |
| Reproducibility | Low: cannot re-test the unnamed site |
| Applicability | Contrary evidence to the idea that sitemap + robots + request-indexing restores indexing. Also a failed recovery attempt as of 2025-03-25 |
| Cost | unknown |
| Limitations | Original poster claimed unique content and correct canonicals; a moderator said the canonical in use made pages look like duplicates of the homepage. Later posts disagree on cause. A 2025-10-14 moderator follow-up asked whether indexing later succeeded; no success confirmation was present in the retrieved thread |
| Claim tag | community_anecdote |
| Outcome label | anecdote |

Observed original post, 2025-03-24: GSC “Crawled – currently not indexed” for blog pages after a subdomain move; sitemap submitted; robots not blocking; no noindex; URL Inspection and manual indexing requested. Follow-up 2025-03-25: “my pages are still not getting indexed.” Moderator reply: delay after URL change “can take months.” Another member reported a news site whose fresh content was not indexed until about 8 hours later and whose traffic had collapsed; that is a separate anecdote with no baseline table.

**Failed experiment / contrary evidence.** Technical submission steps were reported as done and indexing still failed in the short term. Confounders named in-thread: possible wrong canonicals, recent Google update, subdomain move, few external links.

### F29 — r/TechSEO parameter thread: original poster reports canonicals and GSC setup did not resolve crawl-budget worry from parameter URLs

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/TechSEO/comments/1w87dzd/how_do_you_handle_url_parameters_in_seo_without/ |
| Retrieved | 2026-12-19 |
| Technique | Canonical tags and Search Console setup for tracking, filter, sort, and session-id parameters |
| Evidence quality | Low: original post retrieved; comment bodies not retrieved |
| Reproducibility | Low |
| Applicability | Parameter and crawl-waste audits (E06). Official F19/F20 remain the policy baseline |
| Cost | unknown |
| Limitations | Fetch returned the question text only. Search snippets of comments were seen during discovery and are **not** used as findings because the comment bodies were not retrieved. old.reddit.com returned 403 |
| Claim tag | community_anecdote |
| Outcome label | anecdote |

Observed original post, about 3 months before retrieval: the author was “not confident” the parameter crawl-budget problem was resolved “after setting things up in GSC and adding canonical tags.” This is a self-reported incomplete fix, not a measured crawl-stats result.

### F30 — Community consensus on crawl, index, or Markdown tactics is not established from the retrieved sample

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/TechSEO/ |
| Retrieved | 2026-12-19 |
| Technique | Infer community consensus |
| Evidence quality | Unavailable for consensus |
| Reproducibility | n/a |
| Applicability | Prevents over-claiming in later A3 synthesis |
| Cost | n/a |
| Limitations | Front pages, one full Reddit experiment post, one Reddit question without comments, and one WebmasterWorld thread are not a consensus sample. Comment-level Reddit evidence was blocked or stripped by the fetch path |
| Claim tag | unavailable |
| Outcome label | anecdote / unavailable |

---

## Contrary evidence and failed experiments

| Item | What failed or contradicted a simple tactic | Source | Label |
|---|---|---|---|
| Indexing is not guaranteed | Official docs reject automatic indexing or first-place ranking | F02 | verified_outcome |
| Sitemap is not an index switch | Official: sitemap does not guarantee crawl/index | F18 | verified_outcome |
| robots.txt is not a hide tool | Official: disallowed URLs can still appear | F15 | verified_outcome |
| `site:` is not a census | Official operator page limits completeness | F16 | verified_outcome |
| Duplicate URLs are not a manual-action penalty | Official starter-guide myth list | F05 | verified_outcome |
| Crawl-budget work is not for every site | Official crawl-budget guide scope | F20 | verified_outcome |
| Canonicals/GSC setup did not satisfy the OP | Parameter crawl worry remained after those steps | F29 | anecdote |
| Sitemap + request indexing did not restore indexing | WMW crawled-not-indexed thread | F28 | anecdote |
| Markdown alternate/negotiation failed for ChatGPT fetcher | 12/12 HTML fetches in the described test | F23 | anecdote |
| Core-update recovery is not assured | Official: improvements may take months and may not show | F21 | verified_outcome |
| Rank scraping is policy-blocked | Official spam policy on machine-generated Google queries | F10 | verified_outcome |

No fabricated consensus is claimed. Where community replies disagreed, the disagreement is left unresolved because comment bodies were often unavailable.

---

## Rejected or unsupported tactics (from retrieved official sources)

These are documented rejections or policy violations, not community votes:

- Meta keywords as a Google ranking input (F06)
- Keyword stuffing (F06, F08)
- Treating E-E-A-T as a named ranking factor (F06)
- Magic word count (F06)
- Duplicate-URL “penalty” panic (F05)
- robots.txt as a privacy or de-indexing method (F15)
- Unqualified paid ranking links (F12)
- Doorway city/region pages (F09)
- Scaled unoriginal or scraped pages, including unoriginal AI page sets (F11)
- Scraping Google results for rank checks without permission (F10)
- Cloaking, sneaky redirects, hidden text (F08)
- Using `noindex` as a crawl-budget saver on large sites (F20)
- Using robots.txt or URL Removal to canonicalize (F19)

Markdown-for-AI serving is **not** rejected by a retrieved Google policy page in this packet. The retrieved community experiment failed for one ChatGPT fetcher under stated limits (F23).

---

## Applicability to named goals

| Goal | What this packet supports | What remains unmeasured |
|---|---|---|
| E02 | Dated official and community records with evidence labels, including failures | Broader community sample; Reddit comments; local/business cases assigned to other A3 packets |
| E04 | Policy constraints for later buy/reuse/build: no permissionless Google SERP scraping; Search Console as the official first-party monitor | Tool selection itself is out of scope here |
| E06 | Official audit surface: crawl, robots, sitemaps, canonicals, JS rendering, status codes, index coverage limits, traffic-drop diagnosis | No live site audit was run |
| E07 | Official content-quality and scaled-content constraints | No article drafts or keyword data |

---

## Limitations

- Retrieval date is 2026-12-19. Live rankings, crawl stats, and Search Console properties were not accessed.
- Reddit www thread fetches returned original posts without comment bodies. old.reddit.com returned HTTP 403.
- Search-engine snippets were used only to discover URLs. Snippet comment text was not treated as retrieved evidence.
- Search Engine Roundtable statements about Google’s status dashboard were not cross-checked on status.search.google.com because of the extra-source cap.
- One extra Reddit sitemap-index thread was fetched after the 12-source cap and is excluded from findings.
- WebmasterWorld supporter boards were not accessed.
- No community source was treated as a verified ranking outcome.
- This file is a packet partial. It is not `research/community/findings.md`.

## Blocked work

- Reddit comment-thread evidence for F29 and similar threads: comment bodies unavailable; old.reddit.com 403.
- Independent confirmation of the December 2026 core-update completion on Google’s Search Status Dashboard: not fetched within budget.

## Checks actually run

- Fetched all seven required URLs on 2026-12-19.
- Fetched the 12 extra URLs listed above.
- Recorded old.reddit.com 403.
- Did not implement tools, write findings.md, or edit workflow state.
