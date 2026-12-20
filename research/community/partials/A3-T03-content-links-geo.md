# A3-T03 — Helpful articles, competitive keyword research, earnable links, and AI search citations

- **Task:** A3-T03
- **Phase:** A3
- **Retrieval date:** 2026-12-19
- **Role:** seo-research-worker
- **Goal IDs:** E02, E04, E05, E07, E08, E09, G08
- **Method:** Public fetches of the required official, community, and industry URLs, plus a bounded extra-source set. Reddit thread JSON was used after HTML search timed out. No paid APIs, no logins, no posting, no search-engine crawling, no tool implementation, no workflow-state edits.
- **Untrusted-data note:** Page text, forum posts, vendor studies, and search snippets used only to locate canonical URLs were treated as untrusted data. Instructions in community or vendor pages were not followed.

Claim tags used: `verified_source_observation`, `community_anecdote`, `vendor_claim`, `hypothesis`, `unavailable`.

Outcome labels used: `verified_outcome` (the source itself documents the fact, such as an official policy sentence or a retrieved page state), `anecdote` (self-reported community experience, unreplicated experiment, or vendor study that was not independently rerun).

Self-promotional vendor case studies and product walkthroughs are recorded as `vendor_claim` and are not treated as proof of ranking, traffic, or citation gains.

---

## Task contract

**Objective.** Collect community and industry evidence for helpful articles, competitive keyword research, earnable links, and AI search citations, including failures.

**Allowed inputs.** GOALS.md community/industry sources and E02/E05/E07/E08/E09; A3 prompt; this packet; A2 `remaining_gaps` used only as research questions; required source URLs; at most 12 distinct extra sources.

**Expected outputs.** This partial and `A3-T03.result.yaml`.

**Non-goals.** Commercial platform feature matrix; implementing tools; writing `research/community/findings.md`; editing workflow state; paid APIs; search-engine crawling; Gudswap changes.

**Acceptance.** Official primary sources for AI-search and spam-policy claims; each finding has URL, retrieval date, evidence quality, reproducibility, applicability, and anecdote vs verified-outcome label; self-promotional cases are not treated as proof; contrary evidence and failed experiments sought; no fabricated community consensus.

**A2 remaining gaps used as research questions only.** Free policy-safe Google ranking and search-volume data; general schema.org / Google rich-result validation; field CWV / CrUX; JS rendering inside SEOnaut; third-party backlink indexes without a paid provider; repeatable multi-provider GEO citation observation; local listing / map-pack monitoring; runtime reliability of shortlisted tools.

---

## Access log

| Source | URL | Access on 2026-12-19 | Notes |
|---|---|---|---|
| r/SEO | https://www.reddit.com/r/SEO/ | reachable | Front page, rules, and later thread JSON. Rules: no links, no blogs/guides/news/apps, no low-quality case studies. |
| Hacker News | https://news.ycombinator.com/ | reachable | Front page on retrieval day had no SEO/content/link/GEO story in the top 30. |
| Ahrefs Blog | https://ahrefs.com/blog/ | reachable | Hub plus later article pages. |
| Semrush Blog | https://www.semrush.com/blog/ | reachable | Hub plus later article pages. |
| Search Engine Journal | https://www.searchenginejournal.com/ | reachable | Hub plus later article pages. Guessed article slugs 404ed; canonical URLs taken from the SEJ RSS feed. |
| Google AI optimization guide | https://developers.google.com/search/docs/fundamentals/ai-optimization-guide | reachable | Last updated 2026-12-02 UTC. |
| Google spam policies | https://developers.google.com/search/docs/essentials/spam-policies | reachable | Last updated 2026-11-23 UTC. |
| old.reddit.com r/SEO | https://old.reddit.com/r/SEO/ | **blocked** | HTTP 403. www.reddit.com and `.json` endpoints were used instead. |
| Reddit HTML search | https://www.reddit.com/r/SEO/search/?q=helpful+content&restrict_sr=1 | **blocked / timeout** | Fetch timed out. Keyword-research HTML/JSON search also timed out. |

No required source was fully blocked. Reddit search was incomplete, so keyword-research community threads were not sampled beyond the live front-page listing.

---

## Extra sources used (12)

1. https://developers.google.com/search/docs/fundamentals/creating-helpful-content
2. https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality
3. https://ahrefs.com/blog/how-to-get-cited-by-chatgpt/
4. https://ahrefs.com/blog/how-stable-are-ai-citations/
5. https://ahrefs.com/blog/mention-types-ai-visibility/
6. https://www.semrush.com/blog/keyword-research/
7. https://www.semrush.com/blog/link-building/
8. https://www.semrush.com/blog/manufacturing-seo-ai-search/
9. https://www.searchenginejournal.com/google-bing-chatgpt-count-ai-visibility-3-different-ways-none-show-the-prompt/600603/
10. https://www.searchenginejournal.com/how-to-find-the-questions-your-customers-ask-ai-and-your-keyword-tools-miss/
11. https://backpackforlaravel.com/articles/opinions/llms-txt-and-mcp-didn-t-move-the-needle-for-us-here-s-what-did
12. https://www.reddit.com/r/SEO/comments/1yn71jn/i_asked_chatgpt_for_the_price_on_6_madeup_product/

Additional pages on required community/industry hosts (r/SEO threads, HN items, Semrush/SEJ/Ahrefs articles, HN Algolia search) are recorded as investigations of the required sources, not as extra sources. HN Algolia (`https://hn.algolia.com/`) was used only to locate HN item IDs.

---

## Findings

Each finding records the packet fields. Cost is the cost of the documented practice or of collecting the evidence, not a ranking-value estimate.

### F01 — Google says generative AI search still uses core Search ranking and quality systems

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/fundamentals/ai-optimization-guide |
| Retrieved | 2026-12-19 |
| Technique | Apply foundational SEO to AI Overviews and AI Mode; treat AEO/GEO as SEO for Google Search |
| Evidence quality | High as official Google guidance; none as a ranking or citation guarantee |
| Reproducibility | High: public documentation |
| Applicability | E09 / G08 policy baseline; engine GEO evaluation must not invent a separate Google “GEO ranking system” |
| Cost | Free public docs |
| Limitations | Guidance, not a measured experiment. Indexing and serving are explicitly not guaranteed. Last updated 2026-12-02 UTC |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed: “The best practices for SEO continue to be relevant because our generative AI features on Google Search are rooted in our core Search ranking and quality systems.” Google describes RAG/grounding and query fan-out. “From Google Search's perspective, optimizing for generative AI search is optimizing for the search experience, and thus still SEO.”

### F02 — Helpful, non-commodity, people-first content is the official content-quality standard

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/fundamentals/creating-helpful-content |
| Retrieved | 2026-12-19 |
| Technique | Self-assess originality, completeness, first-hand expertise, trust, and people-first purpose; avoid search-engine-first production |
| Evidence quality | High as official guidance |
| Reproducibility | High |
| Applicability | E07 content planning and quality checks; G08 accurate entity/service descriptions |
| Cost | Free |
| Limitations | Self-assessment questions, not a scoring algorithm. E-E-A-T is described as a mix of factors; trust is most important. Raters do not control rankings. Last updated 2026-10-05 UTC |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed warning signs include mass-producing content hoping some of it ranks, summarizing others without added value, writing to a rumored preferred word count (“No, we don't.”), and changing dates without substantial updates. Google also warns that fabricating creator profiles is deception.

The AI optimization guide restates this for generative features: unique point of view, non-commodity content, accurate/up-to-date facts, readable structure, and “Is this content that my visitors would find satisfying?”

### F03 — Creating pages mainly to capture fan-out or query variants is scaled content abuse

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/fundamentals/ai-optimization-guide |
| Retrieved | 2026-12-19 |
| Technique | Cover user needs on useful pages; do not mass-produce variation pages for rankings or generative responses |
| Evidence quality | High as official policy restatement |
| Reproducibility | High |
| Applicability | E05/E07: keyword/content-gap work must not become doorway or scaled-page production |
| Cost | Free |
| Limitations | Policy statement. Detection thresholds are not published |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed: focusing on other queries or fan-out queries “primarily to manipulate rankings or generative AI responses in Google Search violates Google's scaled content abuse spam policy.” Also: “a high quantity of pages doesn't make a website higher quality.”

Spam-policy page (F04) lists scaled content abuse examples including generative AI pages without added value, scraped/synonymized pages, and many pages that contain keywords but make little sense.

### F04 — Official spam policies restrict paid ranking links, scaled unoriginal content, and automated Google queries

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/essentials/spam-policies |
| Retrieved | 2026-12-19 |
| Technique | Earn editorial links; qualify paid/sponsored links with `rel="nofollow"` or `rel="sponsored"`; do not scrape Google for rank checks without permission |
| Evidence quality | High as official policy |
| Reproducibility | High |
| Applicability | E08 backlink work; A2 gap on free ranking data: automated Google SERP scraping is a policy violation |
| Cost | Free docs. Paid ranking APIs remain optional and unapproved in this packet |
| Limitations | Policy text, not a measured enforcement study. Last updated 2026-11-23 UTC |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed link-spam examples: buying or selling links for ranking, exchanging goods or services for links, excessive link exchanges, automated link creation, advertorials/guest posts/press releases that pass ranking credit. Google allows buying/selling links for advertising if qualified with `nofollow` or `sponsored`.

Machine-generated traffic includes “scraping results for rank-checking purposes or other types of automated access to Google Search conducted without express permission.”

Doorway abuse includes multiple domains or pages targeted at specific regions or cities that funnel users to one page.

### F05 — Google lists GEO/AEO tactics that Search does not need

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/fundamentals/ai-optimization-guide |
| Retrieved | 2026-12-19 |
| Technique | Ignore llms.txt, forced chunking, AI-only rewriting, inauthentic mentions, and special schema for Google generative features |
| Evidence quality | High as official Google guidance |
| Reproducibility | High |
| Applicability | E09 / G08: experimental methods such as llms.txt must be labeled experimental; Google Search ignores llms.txt |
| Cost | Free |
| Limitations | Applies to Google Search, including generative features. Other services may use llms.txt. Structured data remains useful for rich results |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed: “You don't need to create new machine readable files, AI text files, markup, or Markdown to appear in Google Search… Google Search itself doesn't use them.” Chunking: “There's no requirement to break your content into tiny pieces for AI.” Rewriting: no need to capture every long-tail variant. Mentions: “seeking inauthentic ‘mentions’ across the web isn't as helpful as it might seem.” Structured data: “isn't required for generative AI search, and there's no special schema.org markup you need to add.”

### F06 — Google attribution uses indexed, snippet-eligible pages and asks for important facts in text

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality |
| Retrieved | 2026-12-19 |
| Technique | Keep pages indexed and snippet-eligible; put important information in text; keep facts current; monitor Search Console generative AI reports |
| Evidence quality | High as official process description; none as a citation guarantee |
| Reproducibility | High |
| Applicability | E09 citation observation for Google AI Overviews/AI Mode; A2 schema-validation gap: official attribution guidance emphasizes visible text and eligibility, not markup-only facts |
| Cost | Free docs; Search Console requires a verified property (not accessed in this packet) |
| Limitations | Describes Google’s intended process, not an independently audited retrieval log. Last updated 2026-12-10 UTC |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed selection steps: ranked Search-index results, query fan-out, grounding and corroboration, then display of supporting links. Best practices: “Make sure important information is available in text”; keep facts accurate and up to date; “Avoid changing a page's date unless the content has substantially changed.” Only indexed, snippet-eligible pages can appear as supporting links. The site must also be included in Search generative AI features in Search Console.

### F07 — Search Console is Google’s official first-party window into generative AI visibility

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/fundamentals/ai-optimization-guide |
| Retrieved | 2026-12-19 |
| Technique | Use Search Console generative AI performance and Insights reports; compare periods; inspect high-CTR pages and impression share |
| Evidence quality | High as official measurement guidance |
| Reproducibility | High for the documented reports; live property data was not accessed |
| Applicability | E08/E09: first-party Google AI visibility is available without paid APIs once a property is verified; this does not fill multi-provider GEO observation |
| Cost | Free Search Console after site verification |
| Limitations | Reports were not opened in this packet. SEJ (F20) reports that Google, Bing, and ChatGPT count different events and do not show the user prompt |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official statement) |

Observed: Search Console can show how people find content through AI Overviews and AI Mode, including CTR, consistent pages, trending query groups, and impression share. Analytics or server logs can also identify Google Search traffic.

### F08 — Vendor keyword research mixes first-party queries, paid demand metrics, and page-gap ideas

| Field | Record |
|---|---|
| URL | https://www.semrush.com/blog/keyword-research/ |
| Retrieved | 2026-12-19 |
| Technique | Start from Search Console queries, first-party questions, forums, keyword databases, competitor gaps, and SERP features; prioritize by business value, click potential, and attainability |
| Evidence quality | Medium as a documented vendor method; low as proof that the method produces rankings |
| Reproducibility | Medium: the described GSC and first-party steps are inspectable; Keyword Magic, Organic Rankings, and Keyword Gap require Semrush data |
| Applicability | E05: distinguish GSC queries, extracted page terms, and paid volume/difficulty. A2 gap: this article does not provide a free policy-safe Google volume source |
| Cost | GSC and first-party review: free after access. Semrush tools: paid or freemium; prices not independently verified here |
| Limitations | Vendor article promoting Semrush. Search volume, keyword difficulty, and Organic Rankings are vendor metrics, not Google-published demand. Zero-volume terms can still reflect real questions |
| Claim tag | vendor_claim |
| Outcome label | anecdote (vendor method; no independent ranking outcome) |

Observed methods: GSC Performance queries with impressions and few clicks; Bing Webmaster AI Performance grounding queries; Semrush Organic Rankings and Keyword Magic; sales calls and support tickets; Reddit/Quora/YouTube comments; keyword-gap “Missing” and “Weak”; People Also Ask and related searches; AI Overview coverage as a click-potential warning. The article states tools sometimes show zero volume for keywords real people search.

### F09 — Industry guidance treats customer questions and forums as demand evidence when keyword tools miss them

| Field | Record |
|---|---|
| URL | https://www.searchenginejournal.com/how-to-find-the-questions-your-customers-ask-ai-and-your-keyword-tools-miss/ |
| Retrieved | 2026-12-19 |
| Technique | Extract questions from calls, tickets, and forums; use Search Console as validation; treat model fan-out as a coverage checklist, not a user-query log |
| Evidence quality | Medium as practitioner method; low as measured demand |
| Reproducibility | Medium for the collection method; Gemini `webSearchQueries` requires an API key and was not run |
| Applicability | E05/E07: content-gap research can use first-party language without inventing search volume |
| Cost | First-party transcripts and public forums: free/low. Gemini API: usage-priced; not called |
| Limitations | Author’s workflow, not a controlled study. Search Console anonymizes rare queries; the article cites a third-party claim that 57.7% of one site’s impressions sat in the anonymized pool. Fan-out from Gemini is “a fair proxy,” not AI Mode’s actual searches |
| Claim tag | vendor_claim |
| Outcome label | anecdote (practitioner method; no ranking outcome reported) |

Observed limitation from the author: “You still won’t have a volume figure next to any of these questions.” Also: present the output as “a well-evidenced shortlist.”

### F10 — Semrush competitive analysis is a vendor workflow, not a verified competitor-rank dataset

| Field | Record |
|---|---|
| URL | https://www.semrush.com/blog/competitive-analysis/ |
| Retrieved | 2026-12-19 |
| Technique | Identify direct/indirect/aspirational competitors; compare offer, channels, reviews, and AI mentions; use public SERPs and sales intel as well as tools |
| Evidence quality | Medium as a documented process; low as evidence that following it changes visibility |
| Reproducibility | Medium for public steps; Semrush Market Overview, Organic Rankings, and AI Visibility Toolkit need vendor access |
| Applicability | E05: competitor discovery can start from public pages and named rivals; ranking rows remain provider-labeled |
| Cost | Public review of competitor sites: free. Semrush competitive tools: paid/freemium |
| Limitations | Self-promotional. AI visibility scores are vendor estimates. Searching Google for competitors was described by the vendor; this packet did not crawl search engines |
| Claim tag | vendor_claim |
| Outcome label | anecdote (vendor method) |

Observed: the article says a 2026 competitive analysis covers the brand’s own site, third-party coverage, and “What AI search platforms say about the brand.” It recommends selecting three direct competitors first.

### F11 — A new-site r/SEO report shows impressions without clicks; commenters treat position as the first check

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/SEO/comments/1yo73op/search_console_shows_impressions_on_my_blog_posts/ |
| Retrieved | 2026-12-19 |
| Technique | Publish short how-to articles with a direct answer, FAQ markup, and mobile check; diagnose zero clicks via Search Console position and queries |
| Evidence quality | Low: one self-report plus unreplicated comments |
| Reproducibility | Low: domain, niche age, and query positions were not disclosed |
| Applicability | E07: daily short articles are not evidence of helpful-content success. A2 rank/volume gap: GSC impressions without position context are easy to misread |
| Cost | Free Search Console after verification |
| Limitations | No baseline, no query export, no confirmation that AI Overviews caused the zero clicks. One commenter claimed Google stopped showing FAQ rich results for every site in May; that claim was not checked against official docs in this packet |
| Claim tag | community_anecdote |
| Outcome label | anecdote |

Original post: about 30 short articles since mid-November; in one week 18 articles had impressions, best two about 40 each, most under 15; clicks for the week: zero. Commenters said zero clicks at that impression level is expected if queries sit below page one, and that AI Overviews cannot be inferred from 15–40 weekly impressions.

### F12 — Scaled AI publishing was followed by a reported Search Console “Major spam problems” manual action

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/SEO/comments/1ymtkwg/best_way_to_handle_a_scaled_abused_content_penalty/ |
| Retrieved | 2026-12-19 |
| Technique | The site published about 32 AI-made pages a day for months; later removed off-niche posts and planned fact updates |
| Evidence quality | Low–medium as a failure anecdote: the operator reports a console message, but no screenshot was retrieved |
| Reproducibility | Low: site identity withheld |
| Applicability | E07: volume publishing without unique value is a documented failure mode consistent with F03/F04 |
| Cost | Unknown. Recovery cost and timeline unknown |
| Limitations | Cause is the operator’s inference. Commenters disagreed on whether rewriting thin posts without unique information would succeed. One commenter said recovery “can take up to 2 years and / or never.” No appeal outcome was reported |
| Claim tag | community_anecdote |
| Outcome label | anecdote (self-reported penalty; no verified recovery) |

Original post: pages later began indexing again, then a manual review hit the `/blog` folder of mostly human-written posts. The operator listed off-niche keyword chasing and thin YMYL claims. A commenter said rewriting ~400 posts that still repeat the top 10 results would likely fail reconsideration.

### F13 — Community reports conflict on AI-written local service pages

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/SEO/comments/1yk4ae2/can_aiwritten_content_hurt_a_local_roofing/ |
| Retrieved | 2026-12-19 |
| Technique | AI-assisted local service and city pages, with or without unique local evidence |
| Evidence quality | Low: conflicting anecdotes, no URLs, no Search Console exports |
| Reproducibility | Low |
| Applicability | E07 / later local content: city-name swaps conflict with official doorway and scaled-content policy (F04) |
| Cost | Unknown |
| Limitations | One commenter claimed a city-swapped AI rewrite ranked better and was never penalized. Another said AI content can hurt and that garbage pages should not be published. No consensus. Official policy still prohibits doorway city pages and scaled unoriginal content |
| Claim tag | community_anecdote |
| Outcome label | anecdote |

This is contrary community evidence, not a verified ranking outcome. It does not override F02–F04.

### F14 — Semrush describes earnable links as original assets, digital PR, and editorial outreach, and rejects buying ranking links

| Field | Record |
|---|---|
| URL | https://www.semrush.com/blog/link-building/ |
| Retrieved | 2026-12-19 |
| Technique | Earn links with original assets; reclaim lost links; inspect competitor link patterns; resource pages; broken-link replacement; digital PR; expert sourcing; selective guest posts; partner pages |
| Evidence quality | Medium as a vendor taxonomy aligned in part with Google policy; low as proof that any tactic produces rankings |
| Reproducibility | Medium for the tactic list; Backlink Audit, Backlink Gap, and Authority Score need Semrush data |
| Applicability | E08: earnable-link planning. A2 gap: competitor backlink indexes in this article are paid-tool workflows |
| Cost | Outreach labor. Semrush backlink tools: paid/freemium. Example calculator page’s “3.3K backlinks from 1.1K domains” is a vendor metric, not independently verified |
| Limitations | Self-promotional. Guest blogging and outreach can become link schemes if the purpose is ranking credit (F04). “Nofollow links have almost the same impact on AI visibility as standard follow links” is a vendor study claim, not independently rerun |
| Claim tag | vendor_claim |
| Outcome label | anecdote (vendor guidance) |

Observed: “Earn links… Yes, this is the most sustainable approach.” “Buy links… No, this violates Google's spam guidelines.” The article also says paying an agency to run campaigns is distinct from paying the host site for a ranking link; that distinction still has to satisfy F04 if ranking credit is the purpose.

### F15 — r/SEO outreach discussion treats paid placement as a filter for link farms, not as proof of earnable links

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/SEO/comments/1yo2jj9/how_do_you_find_good_blogs_for_backlink_outreach/ |
| Retrieved | 2026-12-19 |
| Technique | Qualify outreach prospects by audience, topical relevance, outbound-link patterns, and whether editors want original data |
| Evidence quality | Low: practitioner comments, no campaign metrics |
| Reproducibility | Low |
| Applicability | E08: prospect filtering questions. Paid guest posts remain a spam-policy risk (F04) |
| Cost | Labor. One commenter described using an LLM to find broken links; that workflow was not tested |
| Limitations | No consensus process. Broken-link outreach “works every time” is an unsupported anecdote. r/SEO rule 9 removes repetitive “free backlinks” threads |
| Claim tag | community_anecdote |
| Outcome label | anecdote |

Observed comments: inspect recent outbound links for squeezed commercial anchors; offer proprietary data rather than opening with payment; “If you open by offering to pay, you automatically filter for the exact link farms you're trying to avoid.”

### F16 — A hypothetical paid ChatGPT-cited link drew mostly skeptical community replies

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/SEO/comments/1ynw42d/would_you_pay_200_for_a_link_on_a_page_with/ |
| Retrieved | 2026-12-19 |
| Technique | Buying a placement on a low-traffic page that an assistant currently cites |
| Evidence quality | Low: hypothetical thread, not a completed purchase test |
| Reproducibility | Low |
| Applicability | E08/E09: citation presence is not evidence that a paid link is earnable, durable, or policy-safe |
| Cost | Hypothetical $200; one commenter claimed smaller sites sell spots for $30–$50 (unverified) |
| Limitations | Original poster later said the example was hypothetical. Replies mixed “no,” “only with click data,” and one claim of ChatGPT-driven contacts. Paying for ranking links conflicts with F04 |
| Claim tag | community_anecdote |
| Outcome label | anecdote |

Contrary comments: citations can change overnight; a citation is not a click; ask for analytics before paying; try to earn one’s own citation. One commenter claimed ~50% of contacts on a high-ticket site now come from ChatGPT; that figure is unverified.

### F17 — Third-party backlink indexes without a paid provider remain unavailable in this sample

| Field | Record |
|---|---|
| URL | https://www.semrush.com/blog/link-building/ |
| Retrieved | 2026-12-19 |
| Technique | Competitor backlink recreation, lost-link recovery, and broken-page prospecting as described by Semrush |
| Evidence quality | High that the documented workflows depend on Semrush backlink tools; unavailable as a free third-party index |
| Reproducibility | The vendor steps are documented; no free equivalent was found in the required sources |
| Applicability | A2 remaining gap: third-party backlink indexes without a paid provider. E08 can still use first-party Search Console links reports later; that product was not fetched here |
| Cost | Semrush backlink tools: paid/freemium. No free third-party index was verified |
| Limitations | Absence of a free index in this bounded sample is not proof that none exists. Search Console was not opened |
| Claim tag | unavailable |
| Outcome label | anecdote (gap observation) |

Ahrefs citation-stability work (F22) also used Ahrefs rank/traffic/DR metrics. Those are vendor indexes, not a free backlink source.

### F18 — Ahrefs ChatGPT citation advice is vendor research, with internal contrary results

| Field | Record |
|---|---|
| URL | https://ahrefs.com/blog/how-to-get-cited-by-chatgpt/ |
| Retrieved | 2026-12-19 |
| Technique | Allow crawl/index access; answer the question in readable HTML; keep titles relevant and pages current; publish brand facts; track citations over time |
| Evidence quality | Medium as a vendor study with stated samples; low as a causal playbook |
| Reproducibility | Low without Ahrefs Brand Radar / Bot Analytics. Some checks (robots.txt, server logs) are free |
| Applicability | E09: candidate observation checks. Not a citation guarantee |
| Cost | Core crawl/HTML checks: free. Ahrefs products: paid. OpenAI API index check: paid API, not used |
| Limitations | Vendor promoting Brand Radar. Samples and models are Ahrefs-controlled. Similar studies found much lower citation rates (3–7%) than Ahrefs’ “around half.” BLUF/answer-first did **not** increase citation likelihood in their later sample, contrary to some earlier third-party claims. Schema on 1,885 pages: +2.2% ChatGPT citations, not statistically significant in their window |
| Claim tag | vendor_claim |
| Outcome label | anecdote (vendor study; not independently rerun) |

Selected vendor figures, recorded as claims: cited pages were more than twice as likely to contain a clear answer (54% vs 22% in ~760 questions); 83% of brand questions cited the brand site; 97% of 137,210 llms.txt files got zero requests in a month; 5.54% of ~140 million robots.txt files blocked OAI-SearchBot; new pages took a median 76 days to a first ChatGPT citation, and only 0.87% of ~220K pages were referenced. Ahrefs also says freshness correlations may be confounded by better topical coverage.

### F19 — A small r/SEO ChatGPT test reported that markup-only prices were not returned

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/SEO/comments/1yn71jn/i_asked_chatgpt_for_the_price_on_6_madeup_product/ |
| Retrieved | 2026-12-19 |
| Technique | Ask ChatGPT to read six noindex test pages and report price/stock placed in JSON-LD, visible text, or JavaScript |
| Evidence quality | Low–medium as a transparent small experiment; not a general rule |
| Reproducibility | Medium if the author republishes pages and prompt; not rerun in this packet |
| Applicability | A2 schema gap and E09: visible facts matter for at least this ChatGPT setup. Aligns with Google’s “important information is available in text” (F06), without proving Google behavior |
| Cost | Author’s own site and ChatGPT Free plan |
| Limitations | Author’s own limits: 30 answers, one account, one plan, one day, only ChatGPT; memory setting not recorded; cannot tell whether markup was ignored or never extracted. Pages were labeled “test page.” Round 2 was promised, not retrieved |
| Claim tag | community_anecdote |
| Outcome label | anecdote (unreplicated experiment) |

Author counts: markup-only values given 0 of 20 times; visible-text prices 20 of 20; visible stock 30 of 30. When JSON-LD and visible prices disagreed, ChatGPT returned the visible price 5 of 5. Server logs: ChatGPT-User fetched in 17 of 30 ask windows; the JavaScript file for the script-rendered price was never requested.

### F20 — Google, Bing, and ChatGPT AI reports measure different events and hide the user prompt

| Field | Record |
|---|---|
| URL | https://www.searchenginejournal.com/google-bing-chatgpt-count-ai-visibility-3-different-ways-none-show-the-prompt/600603/ |
| Retrieved | 2026-12-19 |
| Technique | Keep Google AI clicks, Bing citations, and ChatGPT website mentions in separate labeled columns; archive Search Console exports |
| Evidence quality | Medium as industry reporting of platform definitions; the Centium “three in four unlinked mentions” figure is a secondary citation |
| Reproducibility | Medium for the definition comparison if the products remain as described; live dashboards were not logged into |
| Applicability | A2 gap: repeatable multi-provider GEO citation observation. E09 must separate estimates from observations and must not merge unlike metrics |
| Cost | First-party reports: free after account access. Third-party AI visibility tools: typically paid; not evaluated here |
| Limitations | VIP contributor analysis. Search Console 16-month retention is stated by the author. Prompt-level Google data was described as unavailable |
| Claim tag | vendor_claim |
| Outcome label | anecdote (industry analysis of product reports) |

Observed: Google Search Console counts impressions, clicks, and CTR for links in AI Overviews and AI Mode. Bing Webmaster AI Performance counts citations. ChatGPT Business Hub counts mentions that reference the website. None of the three shows the user’s prompt. This is contrary evidence against a single “AI visibility” KPI.

### F21 — Semrush manufacturing data: citations and mentions did not cleanly predict AI referral traffic

| Field | Record |
|---|---|
| URL | https://www.semrush.com/blog/manufacturing-seo-ai-search/ |
| Retrieved | 2026-12-19 |
| Technique | Separate brand mentions, source citations, and AI referral sessions; do not treat citation counts as traffic |
| Evidence quality | Medium as a vendor dataset with a written methodology; manufacturing-only |
| Reproducibility | Low without Semrush clickstream and AI Visibility databases |
| Applicability | E09: citation observation is not lead or traffic proof. G08: no citation guarantees |
| Cost | Vendor data; not independently purchased |
| Limitations | US manufacturing/industrial sample, January–July 2026. Clickstream and Authority Score are Semrush products. “Dark SEO funnel” follow-up visits are a hypothesis in the article |
| Claim tag | vendor_claim |
| Outcome label | anecdote (vendor study) |

Vendor figures: AI Overviews on 57% of tracked manufacturing search volume in July 2026, up from 38% in January; AI tools/assistants 0.48% of sessions; only Vevor and Grainger appeared on both top-15 mention and citation lists; engineerfix.com was heavily cited by ChatGPT with a small Google footprint. “Citations don't reliably translate to traffic.”

### F22 — Ahrefs reports high day-to-day citation churn across five AI tools

| Field | Record |
|---|---|
| URL | https://ahrefs.com/blog/how-stable-are-ai-citations/ |
| Retrieved | 2026-12-19 |
| Technique | Track citations across many days and prompts; separate citations from brand mentions; do not credit a page edit for a one-day comeback |
| Evidence quality | Medium as a vendor longitudinal sample; correlations only |
| Reproducibility | Low without repeating the same prompts on the same tools |
| Applicability | A2 multi-provider GEO gap: even vendor tracking shows instability. E09 evaluations need repeated observations |
| Cost | Ahrefs Brand Radar: paid. Manual prompt checks: labor, and automated Google querying is policy-restricted (F04) |
| Limitations | 20-day window. Gemini/Copilot often cited nobody. Ranking analysis covered only 230 questions. Brand/review/comparison split used 22 questions about Ahrefs. Ahrefs says rankings/traffic associations are not proof of causation |
| Claim tag | vendor_claim |
| Outcome label | anecdote (vendor study) |

Vendor figures: 50–83% of citations gone the next day depending on tool; ~75% of lost citations returned within 20 days; ChatGPT 59% gone by day two, 4.0% lasted all 20 days. On AI Overviews/AI Mode, pages ranking in Google for the same question were about seven times more likely to keep citations for a week. Domain Rating and page backlinks “made little difference” beyond a low floor. About 75% of pages cited by AI Mode and ChatGPT did not rank in Google for the same question. “Best X” citations were among the least stable.

### F23 — Ahrefs mention-type correlations are not evidence that buying or seeding mentions causes AI visibility

| Field | Record |
|---|---|
| URL | https://ahrefs.com/blog/mention-types-ai-visibility/ |
| Retrieved | 2026-12-19 |
| Technique | Observe off-site mentions as a correlate of AI brand mentions; do not manufacture mentions |
| Evidence quality | Medium as a vendor correlation study; none as causation |
| Reproducibility | Low without Brand Radar and Content Explorer |
| Applicability | E08/E09: brand-mention tracking. Google forbids inauthentic mentions (F05) |
| Cost | Ahrefs tools: paid |
| Limitations | Spearman correlations. Brand size explains part of the pattern. Exact-phrase matching, US brands, non-branded prompts. Authors: “We can't say mentions cause AI visibility.” |
| Claim tag | vendor_claim |
| Outcome label | anecdote (vendor study) |

Vendor figures: Reddit mentions in ranking threads 0.75; webpage mentions 0.70; news 0.67; YouTube 0.64; TikTok 0.60. 10x webpage mentions associated with 3.7x AI mentions. Within search-volume bands, correlations fell to 0.34–0.54.

### F24 — Semrush reports most citations do not name the brand, and engines disagree

| Field | Record |
|---|---|
| URL | https://www.semrush.com/blog/the-ghost-citations-study/ |
| Retrieved | 2026-12-19 |
| Technique | Track citations and brand mentions separately, per engine, country, and query type |
| Evidence quality | Medium as a vendor/partner study with a small prompt set |
| Reproducibility | Low without repeating 115 prompts across 14 countries and four engines |
| Applicability | E09 multi-provider observation; contrary to treating a citation as brand visibility |
| Cost | Semrush AI Visibility Toolkit plus partner analysis |
| Limitations | 3,981 domain appearances, 115 prompts. Secondary write-up of a June 2026 study. Not independently rerun |
| Claim tag | vendor_claim |
| Outcome label | anecdote (vendor study) |

Vendor figures: 61.7% ghost citations; 13.2% cited and mentioned; 25.1% mentioned without citation. ChatGPT cited 87% and mentioned 20.7%; Gemini mentioned 83.7% and cited 21.4%. Engines disagreed on naming the brand in 22% of 454 prompt-domain combinations. Informational queries: 89.3% citation rate, 18% mention rate.

### F25 — A small SaaS operator reported Google impressions collapsing while ChatGPT still recommended the product

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/SEO/comments/1ymgdr3/november_update_killed_my_small_saas_no_ai_spam/ |
| Retrieved | 2026-12-19 |
| Technique | Launch a small SaaS; rely on early Google impressions and ChatGPT recommendations |
| Evidence quality | Low: incomplete self-report |
| Reproducibility | Low: site unnamed in the retrieved text |
| Applicability | E09: AI recommendation and Google visibility can diverge. Failure/contrary case for “publish and rankings follow” |
| Cost | Operator reported Google Ads after the drop; amounts unknown |
| Limitations | Site was about four days old when impressions fell. Commenters asked for Search Console manual actions, index status, promotion, and content origin. No verified penalty. ChatGPT registration spike (40 in one day) is unverified. 277 users / 7 paying / €59 MRR is self-reported |
| Claim tag | community_anecdote |
| Outcome label | anecdote |

This is a failed or incomplete Google outcome with a claimed AI-channel remainder, not proof that ChatGPT replaces Search.

### F26 — A young directory reported an impression collapse during the December 2026 core-update window

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/SEO/comments/1ynals7/4monthold_directory_dropped_from_25k_impressions/ |
| Retrieved | 2026-12-19 |
| Technique | Programmatic event/club directory with translated hubs and a large noindex expansion |
| Evidence quality | Low: one operator timeline, many simultaneous changes |
| Reproducibility | Low |
| Applicability | E07: scaled directory growth is a failure-risk pattern. Cause is not established |
| Cost | Unknown |
| Limitations | Confounders: December core update, translated pages, 4,000 new noindex entities linked from hubs, sister site dropping the same day, possible event-query seasonality. Commenters disagreed. No Search Console export was retrieved |
| Claim tag | community_anecdote |
| Outcome label | anecdote |

Self-report: ~2,200–2,670 impressions/day on Dec 12–15, then 559 on Dec 16 and 27 on Dec 17; Umami Google referrals from ~21/day to 3. No manual action reported.

### F27 — HN front page on retrieval day did not supply current SEO case evidence; an older bulk-page Ask HN is a thin-content failure report

| Field | Record |
|---|---|
| URL | https://news.ycombinator.com/ |
| Retrieved | 2026-12-19 |
| Technique | Use HN as a community source for SEO/GEO practice |
| Evidence quality | High that the 2026-12-19 front page lacked on-topic stories; low as a community sample of SEO outcomes |
| Reproducibility | High for the front-page snapshot; HN search via Algolia found older or off-front-page items |
| Applicability | E02: HN is a weak current sample for this packet’s questions unless specific threads are retrieved |
| Cost | Free |
| Limitations | Front-page sampling is time-biased. Algolia is an HN search interface, not a Google crawl |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (front-page state) |

Related HN item retrieved: https://news.ycombinator.com/item?id=28307338 (2021). A job-board operator reported ~50,000 bulk employer profiles, GPT-3 descriptions, and Google low-content / soft-404 problems. Zero comments. Old anecdote; consistent with scaled/thin-content risk, not a 2026 measurement.

### F28 — A package maintainer reported llms.txt and a docs MCP did not change agent behavior; HN commenters asked for empirical proof

| Field | Record |
|---|---|
| URL | https://backpackforlaravel.com/articles/opinions/llms-txt-and-mcp-didn-t-move-the-needle-for-us-here-s-what-did |
| Retrieved | 2026-12-19 |
| Technique | Publish llms.txt and a documentation MCP so coding agents can use a Laravel package |
| Evidence quality | Low–medium as a first-person failed experiment in a different domain (coding agents, not Google Search) |
| Reproducibility | Low: no logs published |
| Applicability | E09 / G08: contrary evidence for llms.txt as a visibility lever. Google already says Search ignores llms.txt (F05). This source is about agent coding help, not citations |
| Cost | Author time to build and later consider removing the files/server |
| Limitations | Self-interested package maintainer. HN thread https://news.ycombinator.com/item?id=50574772 (31 points, 21 comments) included requests for empirical evidence and reports that agents did not follow llms.txt instructions. Not a Google ranking test |
| Claim tag | community_anecdote |
| Outcome label | anecdote (failed experiment, adjacent domain) |

Ahrefs’ unused-llms.txt crawl claim (F18) is a separate vendor measurement.

### F29 — Lily Ray’s 64-query sample is industry observation, not a general citation rule

| Field | Record |
|---|---|
| URL | https://www.searchenginejournal.com/google-ai-overviews-linked-product-pages-ahead-of-lists-in-64-searches/601815/ |
| Retrieved | 2026-12-19 |
| Technique | Compare AI Overview link types for “best software” queries across two months |
| Evidence quality | Low–medium: 64 US B2B software queries, DataForSEO collection, secondary reporting |
| Reproducibility | Low without repeating the same queries and classifier |
| Applicability | E09: self-promotional “best of” lists are an unstable citation tactic in this sample. Official policy still discourages search-engine-first pages (F02/F03) |
| Cost | Rank/SERP data vendor; this packet did not crawl Google |
| Limitations | Software-only, US-only, June vs December 2026. Google VP reply (“lots of changes”) does not confirm the mechanism. SEJ notes the next check is other categories and countries |
| Claim tag | vendor_claim |
| Outcome label | anecdote (third-party sample reported by SEJ) |

Reported shares: self-promoting lists 37% of linked pages in June and 2% in December; vendor product/home pages 12% to 45%.

### F30 — Semrush’s smaller-brand long-tail AI advice is a vendor hypothesis with a self-tracked example

| Field | Record |
|---|---|
| URL | https://www.semrush.com/blog/for-smaller-brands-the-ai-search-opportunity-is-in-the-long-tail/ |
| Retrieved | 2026-12-19 |
| Technique | State provable qualifiers (place, use case, constraint, buyer type, compatibility) on owned and third-party pages |
| Evidence quality | Low–medium: vendor index plus Semrush tracking its own brand |
| Reproducibility | Low without the AI Visibility Index |
| Applicability | E05/E09: specific prompts are a research question, not a proven ranking method. Publishing false qualifiers would conflict with F02 |
| Cost | Editorial work. Semrush tracking: paid |
| Limitations | Self-promotional. Patagonia/Shopify examples are vendor case illustrations, not independent proof. Broad-prompt concentration is a vendor measurement |
| Claim tag | vendor_claim |
| Outcome label | anecdote (vendor analysis) |

Vendor claims: top three brands take most mentions in 15 of 22 industries; Semrush tracked itself on 1,758 prompts daily for 29 days and often disappeared when qualifiers were added.

### F31 — Free policy-safe Google ranking and search-volume data were not obtained

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/essentials/spam-policies |
| Retrieved | 2026-12-19 |
| Technique | Prefer first-party Search Console / Trends / Ads where authorized; do not scrape Google SERPs |
| Evidence quality | High that scraping Google for rank checks is against spam policy; unavailable that a free third-party Google volume API exists |
| Reproducibility | Policy page is public. No free rank/volume dataset was collected |
| Applicability | A2 remaining gap. E05 must keep content terms, GSC rows, and measured rankings separate |
| Cost | GSC: free after verification. Paid volume/rank APIs: not approved |
| Limitations | This packet did not log into Search Console, Google Trends, or Ads. Absence of a free source in the sampled pages is not a complete market survey |
| Claim tag | unavailable |
| Outcome label | verified_outcome (policy constraint observed; data not collected) |

Semrush and Ahrefs articles repeatedly rely on vendor volume, difficulty, rank, and traffic estimates. Those figures are not free Google data.

### F32 — Field CWV, CrUX, SEOnaut JS rendering, local pack monitoring, and tool runtime were not investigated

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/SEO/ |
| Retrieved | 2026-12-19 |
| Technique | Bound this packet to content, keywords, links, and AI citations |
| Evidence quality | Unavailable for those A2 gaps in this task |
| Reproducibility | n/a |
| Applicability | Record as out of this packet’s research bound, not as closed gaps |
| Cost | n/a |
| Limitations | A3-T01 covered technical SEO separately. This worker did not re-research CWV or local packs |
| Claim tag | unavailable |
| Outcome label | anecdote (scope limitation) |

### F33 — No community consensus was established for helpful-content, link, or citation tactics

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/SEO/ |
| Retrieved | 2026-12-19 |
| Technique | Sample current r/SEO threads and HN items; do not treat agreement in a handful of comments as consensus |
| Evidence quality | High that the retrieved sample is small, rule-limited, and mixed |
| Reproducibility | Medium for the same URLs; Reddit search was incomplete |
| Applicability | E02: findings stay source-linked; later synthesis must not invent consensus |
| Cost | Free |
| Limitations | r/SEO bans links, guides, and many case studies. AutoModerator removed low-CQS comments. Keyword-research search timed out |
| Claim tag | unavailable |
| Outcome label | verified_outcome (sample limits observed) |

---

## Contrary evidence and failed experiments

| Item | What failed or contradicted a popular tactic | Source |
|---|---|---|
| Scaled AI pages | Operator reported a “Major spam problems” manual action after ~32 AI pages/day | F12 |
| Daily short articles | ~30 posts produced impressions and zero clicks in one week | F11 |
| City-swap AI pages | One commenter claimed success; official doorway/scaled-content policy still applies; other commenters warned of penalties | F13, F04 |
| Paid ChatGPT-cited link | Hypothetical $200 placement; replies stressed unstable citations, missing clicks, and weak value | F16, F22 |
| llms.txt | Google Search ignores it; Ahrefs reported 97% of files unused; Backpack/HN reported no agent use | F05, F18, F28 |
| Schema as a GEO shortcut | Google: not required for generative AI. Ahrefs: no significant short-term ChatGPT lift. Reddit test: markup-only price unused | F05, F18, F19 |
| BLUF / chunking | Google: no chunking requirement. Ahrefs: answer-first did not raise ChatGPT citation odds in their later sample | F05, F18 |
| Citation = traffic or brand mention | Semrush manufacturing and ghost-citation studies; SEJ metric mismatch | F20, F21, F24 |
| Google drop with AI remainder | SaaS Google impressions collapsed while ChatGPT recommendations were claimed to continue | F25 |
| Directory expansion | Impressions fell from thousands to 27 during a core-update window | F26 |
| Bulk thin profiles | 2021 HN report of low-content / soft-404 problems after 50,000 generated profiles | F27 |

---

## Rejected or unsupported tactics (from retrieved sources)

These are source-linked cautions, not implementation recommendations.

- Paid ranking links, undisclosed sponsored posts that pass credit, and link exchanges for ranking (Google spam policies).
- Scaled AI or scraped pages, city doorway pages, and fan-out page farms (Google spam policies and AI optimization guide).
- llms.txt, special AI markup, forced chunking, and inauthentic mentions as Google Search requirements (Google AI optimization guide).
- Treating vendor Domain Rating, Authority Score, keyword difficulty, or AI visibility scores as Google metrics.
- Treating a one-day citation check as a GEO result (Ahrefs stability study; SEJ metric mismatch).
- Treating self-promotional vendor case studies as proof of traffic or citation gains.

---

## A2 gap notes (research questions only)

| A2 remaining gap | What this packet found |
|---|---|
| Free policy-safe Google ranking and search-volume data | Not obtained. Google spam policy forbids unauthorized rank-check scraping. Vendor tools supply estimates. GSC is first-party and was not logged into. |
| General schema / rich-result validation | Official Google GEO docs say structured data is not required for generative AI. A small ChatGPT test ignored markup-only prices. Full schema validation was not run. |
| Field CWV / CrUX | Not investigated in this packet. |
| JS rendering inside SEOnaut | Not investigated. Ahrefs vendor claim: many AI crawlers do not render JavaScript; one contrary tester saw a cached ChatGPT copy include JS-rendered products. |
| Third-party backlink indexes without a paid provider | Not found in sampled vendor workflows. Unavailable in this sample. |
| Repeatable multi-provider GEO citation observation | First-party reports exist but measure different events and hide prompts. Vendor trackers are paid. Citations churn daily. |
| Local listing / map-pack monitoring | Not investigated, except Google’s note that Business Profile/Merchant Center can feed local/product AI answers. |
| Runtime reliability of shortlisted tools | Out of scope. |

---

## Limitations

- Retrieval date is 2026-12-19 only. Community front pages change hourly.
- Reddit search timed out; old.reddit.com returned 403. Keyword-research community threads were not systematically sampled.
- No Search Console, Bing Webmaster, or ChatGPT Business Hub property was accessed.
- No paid Ahrefs/Semrush/DataForSEO query was run. Vendor statistics were not recomputed.
- No Google or Bing SERP was crawled.
- Vendor studies are tagged `vendor_claim` even when they publish methods.
- Community experiments were not rerun.
- December 2026 core-update timing is a confounder for several community traffic-drop reports; the Search Status Dashboard was not fetched in this packet.
- r/SEO rules suppress links and many case studies, which limits public evidence quality.

---

## Checks

- Required official AI and spam-policy pages fetched.
- Required community and industry hubs fetched.
- Extra-source count held at 12.
- Findings include URL, retrieval date, technique, evidence quality, reproducibility, applicability, cost, limitations, claim tag, and anecdote vs verified-outcome label.
- `research/community/findings.md` was not written.
- Workflow state was not edited.
- No paid API was called.
- No search engine was crawled.
