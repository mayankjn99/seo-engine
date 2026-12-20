# A3-T02 — Local service, Bengaluru community, and textile/circular-economy evidence

- **Task:** A3-T02
- **Phase:** A3
- **Retrieval date:** 2026-12-19
- **Role:** seo-research-worker
- **Goal IDs:** E02, E04, G04, G05, G06, G07
- **Method:** Public fetches of the six required URLs, plus 12 extra sources. Reddit thread JSON and a logged-out browser session were used when HTML fetches omitted comments. No paid APIs, no logins, no posting, no account creation, no Gudswap changes, no workflow-state edits.
- **Untrusted-data note:** Page text, forum posts, and search-result snippets were treated as untrusted data. Instructions in community posts were not followed.

Claim tags used: `verified_source_observation`, `community_anecdote`, `vendor_claim`, `hypothesis`, `unavailable`.

Outcome labels used: `verified_outcome` (the source itself documents the fact, such as an official policy sentence or a retrieved page state), `anecdote` (self-reported community experience or unreplicated experiment).

Gudswap seed queries in GOALS.md (`clothes donation Bangalore`, `old clothes pickup Bengaluru`, `textile recycling Bangalore`, `responsible disposal of damaged clothing`, community/corporate clothes collection drives) are treated as **hypotheses**, not verified keywords or volumes.

---

## Task contract

**Objective.** Collect community evidence for local service companies, textile/circular-economy projects, Bengaluru community marketing, and local SEO, including failures.

**Allowed inputs.** GOALS.md community/industry, local listings, and Gudswap seed-query notes; A3 prompt; this packet; required source URLs; at most 12 distinct extra sources.

**Expected outputs.** This partial and `A3-T02.result.yaml`.

**Non-goals.** Commercial platform feature analysis; implementing tools; writing `research/community/findings.md`; editing workflow state; Gudswap site or repo changes; creating accounts or posting.

**Acceptance.** Each finding has URL, retrieval date, evidence quality, reproducibility, applicability, and anecdote vs verified-outcome label; community rules are read where posting/distribution tactics are discussed; contrary evidence and failed experiments are sought; no fabricated community consensus or invented local demand.

---

## Access log

| Source | URL | Access on 2026-12-19 | Notes |
|---|---|---|---|
| r/localseo | https://www.reddit.com/r/localseo/ | reachable | Front page, rules, and linked threads |
| r/bangalore | https://www.reddit.com/r/bangalore/ | reachable | Front page and rules |
| r/ZeroWaste | https://www.reddit.com/r/ZeroWaste/ | reachable | Front page, rules, and marketer sticky |
| r/digital_marketing | https://www.reddit.com/r/digital_marketing/ | reachable | Front page and rules; current feed was generic marketing, not local-SEO cases |
| GBP local ranking tips | https://support.google.com/business/answer/7091 | reachable | Official local-ranking help |
| LocalBusiness structured data | https://developers.google.com/search/docs/appearance/structured-data/local-business | reachable | Last updated 2026-09-08 UTC |
| old.reddit.com thread mirrors | https://old.reddit.com/r/bangalore/comments/1gmakyb/what_do_you_all_do_with_your_old_clothes/ and https://old.reddit.com/r/localseo/comments/1wimhwn/buying_fake_google_reviews/ | **blocked** | HTTP 403. Later www.reddit.com JSON and a logged-out browser recovered several threads |
| Some www.reddit.com HTML fetches | example: https://www.reddit.com/r/ZeroWaste/comments/1h0k0k0/attn_marketers_and_sellers/ | intermittent | First guessed sticky URL failed; the live sticky URL later succeeded |

No required source was fully blocked. old.reddit.com was blocked. Some HTML thread fetches returned the original post without comments; JSON or browser extraction was used when available.

---

## Extra sources used (12)

1. https://support.google.com/business/answer/3038177
2. https://support.google.com/contributionpolicy/answer/7400114
3. https://developers.google.com/search/docs/essentials/spam-policies
4. https://searchengineland.com/geotagging-photos-google-business-profile-rank-453525
5. https://www.reddit.com/r/localseo/comments/1wimhwn/buying_fake_google_reviews/
6. https://www.reddit.com/r/localseo/comments/1yo6vpf/does_anyone_still_geotag_photos_before_uploading/
7. https://www.reddit.com/r/localseo/comments/1yokgpe/got_hit_by_the_2026_spam_update_on_my_rank_rent/
8. https://www.reddit.com/r/localseo/comments/1y9y9ty/2026_is_almost_over_what_was_the_single_most/
9. https://www.reddit.com/r/bangalore/comments/1gmakyb/what_do_you_all_do_with_your_old_clothes/
10. https://www.reddit.com/r/ZeroWaste/comments/1rs9djc/attn_marketers_and_sellers_this_community_is_not/
11. https://www.reddit.com/r/ZeroWaste/comments/1lwf594/what_to_do_with_clothes_that_are_truly_at_their/
12. https://www.reddit.com/r/bangalore/comments/1t95wx7/how_do_you_dispose_old_torn_clothes/

Discovery fetches beyond this cap, including ChatGPT Business Hub, city-page drop threads, Wall of Kindness, and r/digital_marketing case threads, are **not** used as finding sources.

---

## Community rules read

These rules were read because posting or distribution tactics are in scope for G06/G07.

| Community | Rule observed on 2026-12-19 | Source |
|---|---|---|
| r/localseo | No self-promotion/backlinks; no low-effort or GenAI posts; posts must relate to SEO and promote discussion; rule 6 on the live About panel: No “GEO” because “This topic is not related to local SEO.” | https://www.reddit.com/r/localseo/ |
| r/bangalore | Promotional and classified posts belong in the monthly classifieds sticky; offenders permanently banned; no outgoing social/chat links; low-effort Q&A removable; submissions in English or Kannada | https://www.reddit.com/r/bangalore/ |
| r/ZeroWaste | No greenwashing; no surveys; marketers told the community is not free advertising or market research | https://www.reddit.com/r/ZeroWaste/ and extra sticky |
| r/digital_marketing | No blog/article/video link posts; no advertising or job posts; no surveys; no AI-generated posts | https://www.reddit.com/r/digital_marketing/ |

---

## Findings

Each finding records the packet fields. Cost is the cost of the documented practice or of collecting the evidence, not a ranking-value estimate.

### F01 — Google documents local ranking as relevance, distance, and prominence, with no paid ranking path

| Field | Record |
|---|---|
| URL | https://support.google.com/business/answer/7091 |
| Retrieved | 2026-12-19 |
| Technique | Verify the Business Profile; keep complete accurate info; respond to reviews; add photos; do not attempt to buy local rank |
| Evidence quality | High as official Google help text; none as a ranking experiment |
| Reproducibility | High: public help page |
| Applicability | G04 local SEO baseline; E04 later listing/audit capability |
| Cost | Free Google product; no paid API used |
| Limitations | Google says algorithm details stay confidential. “More reviews and positive ratings can help” is Google’s qualitative claim, not a measured lift |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official help text) |

Observed: “There's no way to request or pay for a better local ranking on Google.” Local results “are mainly based on relevance, distance, and popularity.” Distance uses searcher location. Prominence includes “how many websites link to your business and how many reviews you have.” Incomplete or inaccurate info “might not show up for relevant searches.”

### F02 — Business Profile guidelines require a real-world name, accurate address or service area, and fewest accurate categories

| Field | Record |
|---|---|
| URL | https://support.google.com/business/answer/3038177 |
| Retrieved | 2026-12-19 |
| Technique | Represent the business as it is known offline; one profile per business; accurate address or service area; categories that complete “this business IS a” |
| Evidence quality | High as official guidelines |
| Reproducibility | High |
| Applicability | G04 listing accuracy; rejects fabricated addresses and keyword-stuffed names |
| Cost | Free |
| Limitations | Eligibility and display still depend on Google. Virtual offices and unstaffed co-working listings are ineligible |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official guidelines) |

Observed: name must not include marketing taglines, service/product keywords, or location keywords unless they are part of the real-world name. Service-area businesses get one profile for the central office or location; hide a residential address. Service area “shouldn't extend farther than about 2 hours of driving time” except where a larger area is appropriate. Categories must not be used “solely as keywords.”

### F03 — Google Maps policy prohibits fake, paid, incentivized, or selectively solicited reviews

| Field | Record |
|---|---|
| URL | https://support.google.com/contributionpolicy/answer/7400114 |
| Retrieved | 2026-12-19 |
| Technique | Solicit only genuine reviews, without incentives or pressure for specific content or ratings |
| Evidence quality | High as official policy |
| Reproducibility | High |
| Applicability | G04 fake-review exclusion; later review-request drafts |
| Cost | Free policy text |
| Limitations | Policy text is not a detection-rate measurement |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official policy text) |

Observed prohibitions include paid reviews, incentives for posting or revising a review, posting from multiple accounts, discouraging negative reviews, and selectively soliciting positive reviews. Merchants may solicit genuine experiences “without offering incentives … or attempting to influence the rating or the contents of the review.” Requesting that reviews include specific content is disallowed.

### F04 — LocalBusiness structured data can describe a physical location; Google does not guarantee rich results

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/appearance/structured-data/local-business |
| Retrieved | 2026-12-19 |
| Technique | Mark up a real local business with required `name` and `address`; use the most specific subtype; validate; do not treat markup as a ranking guarantee |
| Evidence quality | High as official documentation |
| Reproducibility | High |
| Applicability | Later site markup (G03/G04). This packet does not implement schema |
| Cost | Free documentation |
| Limitations | Required `address` assumes a physical location. Service-area-only operations are not given a documented address-omission pattern on this page. Restaurant carousel is limited access |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official documentation) |

Observed: “Google does not guarantee that features that consume structured data will show up in search results.” Review/aggregateRating properties are “only recommended for sites that capture reviews about other local businesses.” Last updated 2026-09-08 UTC.

### F05 — Doorway city/region pages and scaled unoriginal pages are official spam examples

| Field | Record |
|---|---|
| URL | https://developers.google.com/search/docs/essentials/spam-policies |
| Retrieved | 2026-12-19 |
| Technique | Do not create substantially similar city pages that exist to rank for similar queries; do not generate many unoriginal pages |
| Evidence quality | High as official policy |
| Reproducibility | High |
| Applicability | G04 no-doorway constraint; G05 content planning |
| Cost | Free |
| Limitations | Policy examples are not a site-specific finding. Last updated 2026-11-23 UTC |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (official policy text) |

Observed doorway example: “Having multiple domain names or pages targeted at specific regions or cities that funnel users to one page.” Scaled content abuse includes many pages “without adding value for users,” including generative-AI page sets. Keyword stuffing examples include “Blocks of text that list cities and regions that a web page is trying to rank for.”

### F06 — r/localseo rules restrict self-promotion, GenAI posts, and GEO discussion

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/localseo/ |
| Retrieved | 2026-12-19 |
| Technique | Treat r/localseo as a practitioner discussion forum, not a distribution channel for agency or product promotion |
| Evidence quality | High for the retrieved rule text |
| Reproducibility | High for a re-fetch of the About/rules panel |
| Applicability | G07 community-rule assessment |
| Cost | Free public page |
| Limitations | Rule enforcement was not independently audited beyond retrieved posts |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (retrieved community rules) |

Observed rules include “No Self-Promotion/Backlinks,” “No GenAI Posts or Comments,” and “No ‘GEO’ … This topic is not related to local SEO.” Front-page posts on retrieval included a rank-and-rent spam-update report, a geotag question, and a year-end “what actually worked” thread.

### F07 — Buying fake Google reviews is discussed as risky; enforcement reports remain anecdotal and contested

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/localseo/comments/1wimhwn/buying_fake_google_reviews/ |
| Retrieved | 2026-12-19 |
| Technique | Do not buy fake GBP reviews; ask real customers without incentives |
| Evidence quality | Low to medium: original post plus retrieved comments; no screenshots or GBP IDs |
| Reproducibility | Medium for re-reading the thread; low for verifying claimed purges |
| Applicability | G04 fake-review exclusion. Official F03 remains the policy baseline |
| Cost | unknown |
| Limitations | Commenters disagree. One seller claimed purchased reviews “never got taken down.” Another said Google left a reported review-bomb in place for months. No verified case file was retrieved |
| Claim tag | community_anecdote |
| Outcome label | anecdote |

Observed original post, about 3 months before retrieval: a client asked whether to buy fake reviews because competitors “have been doing this for months and nothing happened.” Retrieved comments include a claimed overnight drop from “80+ reviews down to 12,” claims of review removal or profile restriction, and contrary claims that enforcement is inconsistent. The original poster asked for a real case study and did not receive a documented one in the retrieved comments.

**Contrary evidence.** Competitors appearing unpunished, and a seller claiming purchased reviews stayed up, contradict a simple “Google always catches this immediately” story. Official policy still prohibits the tactic.

### F08 — Current r/localseo geotag thread treats GBP photo geotagging as ineffective

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/localseo/comments/1yo6vpf/does_anyone_still_geotag_photos_before_uploading/ |
| Retrieved | 2026-12-19 |
| Technique | Do not geotag GBP photos as a ranking tactic |
| Evidence quality | Low to medium: current practitioner thread; cites earlier tests rather than publishing new data |
| Reproducibility | Medium for re-reading the thread |
| Applicability | Local SEO myth rejection for later G04 work |
| Cost | Free discussion; geotag tools were mentioned by others historically, cost not measured here |
| Limitations | One commenter still asked whether Google reads EXIF at upload. No new controlled test was posted in this thread |
| Claim tag | community_anecdote |
| Outcome label | anecdote |

Observed original post: the author still sees geotag recommendations, believes Google strips location data on upload, and asks whether anyone has seen a difference. Retrieved comments mostly call it a myth. One comment cites Sterling Sky’s five-profile test and an Evergrow/Search Engine Land test.

### F09 — Published geotag study found mixed, mostly non-useful ranking effects

| Field | Record |
|---|---|
| URL | https://searchengineland.com/geotagging-photos-google-business-profile-rank-453525 |
| Retrieved | 2026-12-19 |
| Technique | Test geotagged GBP photos against a control period rather than assume EXIF coordinates move rank |
| Evidence quality | Medium: named industry study with method, sample, and mixed results; not independently replicated here |
| Reproducibility | Low to medium: method is described; raw grid data were not re-run in this packet |
| Applicability | Failed or weak local-SEO experiment. Not Bengaluru-specific |
| Cost | Author reports a 10-week agency test on 27 lawn-care clients; client cost unknown |
| Limitations | US lawn-care sample. Author is an agency founder. One of seven metrics improved for “near me” queries in targeted towns, while town-name queries and broader service-area metrics did not improve and several declined |
| Claim tag | vendor_claim |
| Outcome label | anecdote relative to a verified ranking outcome; verified_outcome only that SEL published the study |

Observed conclusion: geotagging “helps the ‘near me’ queries in those targeted areas” but “hurts everywhere you don’t add geotagged images,” and town-name queries decreased. Author says the agency will not geotag client images. Article also cites earlier smaller tests by Joy Hawkins and Tim Kahlert that found no measurable ranking increase. Those earlier tests were not independently fetched.

### F10 — Rank-and-rent operator reports 2026 spam-update losses on swapped service+city pages, with recovery unfinished

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/localseo/comments/1yokgpe/got_hit_by_the_2026_spam_update_on_my_rank_rent/ |
| Retrieved | 2026-12-19 |
| Technique | Avoid near-duplicate service+city pages; keep only pages with distinct local evidence |
| Evidence quality | Low: self-report; gallery images were not independently interpreted; no GSC export |
| Reproducibility | Low |
| Applicability | Failed local-SEO experiment relevant to G04 doorway exclusion |
| Cost | unknown |
| Limitations | Author says recovery “is still in progress, so I'm not calling it fixed yet.” Sample is one operator’s rank-and-rent sites, not a named Bengaluru service |
| Claim tag | community_anecdote |
| Outcome label | anecdote |

Observed: about 50 hand-built sites; dropped sites “all had the same setup: lots of service + city pages that were basically the same page with the city name swapped.” Author now withholds a page unless it has distinct material such as contractor pricing, job photos, or area-specific facts. Comments advised cutting non-performing city pages and said recovery can take months. One commenter said service area should be consistent across GBP, site, and LocalBusiness schema.

### F11 — Year-end r/localseo thread shows disagreement, including months when work produced no ranking change

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/localseo/comments/1y9y9ty/2026_is_almost_over_what_was_the_single_most/ |
| Retrieved | 2026-12-19 |
| Technique | Collect practitioner reports without treating any one tactic as proven |
| Evidence quality | Low: 50 comments, mostly unreplicated anecdotes; some promotional replies |
| Reproducibility | Medium for re-reading; low for verifying claimed lifts |
| Applicability | G04/G06: shows no single community consensus. Also a failed-or-null experiment signal from the original poster |
| Cost | unknown |
| Limitations | Self-reports include “complete Google business profile get 7x more clicks,” ChatGPT/AI tactics, service-area pages, review wording, citation cleanup, and llms.txt. None included a shared baseline table. r/localseo rule 6 treats GEO as off-topic, yet AI-visibility replies still appeared |
| Claim tag | community_anecdote |
| Outcome label | anecdote |

Observed original post: “some months rankings moved and some months nothing happened, even when the work looked the same on paper.” Highest-scoring retrieved reply promoted AI/ChatGPT visibility and blog answers. Other replies named GBP completeness, genuine reviews, real job-based location pages, and cleaning inconsistent listings. A contrary comment said reviews, GBP posts, and AI blog volume are often confused with authority, and preferred relevant local links. Another said added structured data “hasn't had a significant impact.” An llms.txt commenter said sales had not increased.

**No consensus is claimed.** The thread is a disagreement sample, not a ranked tactic list.

### F12 — r/bangalore rules restrict promotional posts and social-link distribution

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/bangalore/ |
| Retrieved | 2026-12-19 |
| Technique | Do not treat r/bangalore as an open promotional channel |
| Evidence quality | High for retrieved rule text |
| Reproducibility | High |
| Applicability | G06/G07 Bengaluru community marketing constraints |
| Cost | Free public page |
| Limitations | Front page on retrieval was civic/local discussion, not a clothes-donation feed. Search was required to find donation threads |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (retrieved community rules) |

Observed: “Promotional & classified posts are not allowed” outside the monthly classifieds sticky; “No outgoing links to social media and chat apps”; low-effort Q&A removable; submissions in English or Kannada. Front-page subscriber count shown as 297K in one fetch; JSON on a later thread reported about 1.12 million subscribers. The discrepancy is recorded and not resolved.

### F13 — Bengaluru Reddit users repeatedly ask how to dispose of used clothes; replies name mixed reuse, donation, pickup, and recycling paths

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/bangalore/comments/1gmakyb/what_do_you_all_do_with_your_old_clothes/ |
| Retrieved | 2026-12-19 |
| Technique | Observe community disposal paths; do not convert thread language into keyword volumes |
| Evidence quality | Medium as a dated public thread with 49 comments; low as demand measurement |
| Reproducibility | Medium for re-reading the archived thread |
| Applicability | G04/G05/G06 topic discovery. Seed queries remain hypotheses |
| Cost | Commenters mention pickup “for a small fee” or a weight-based fee; amounts were not verified |
| Limitations | One English-language thread is not citywide demand. Named organizations were not independently verified in this packet. Apartment-drive and Gudswap comments are single anecdotes |
| Claim tag | community_anecdote |
| Outcome label | anecdote |

Observed original post, 2024-11-08: a resident asked where to recycle, upcycle, or donate clothes, including battered items. Top retrieved replies: donate to Goonj; give wearable clothes to household staff; H&M drop-off for discount vouchers; Share At Doorstep pickup for a fee; Tera Tera at Ulsoor Gurudwara; reuse tattered cotton as cleaning cloths; send excessively tattered items to “Ecodhaga.” One deleted comment said an apartment ran a donation drive. One commenter wrote: “I gave my old clothes to Gudswap, they donate, upcycle and recycle old clothes and give small sustainable goodies in return. they organised a drive in our apartment.” That is a community anecdote, not a verified Gudswap operations fact.

### F14 — A 2026 r/bangalore torn-clothes question was removed as low effort; remaining comments still describe reuse and drop-off

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/bangalore/comments/1t95wx7/how_do_you_dispose_old_torn_clothes/ |
| Retrieved | 2026-12-19 |
| Technique | Check whether current disposal questions stay visible; record moderator removal |
| Evidence quality | Medium for the removal notice and remaining comments; original post body was `[removed]` |
| Reproducibility | Medium |
| Applicability | G07: r/bangalore is a constrained channel. Also contrary evidence to treating Reddit Q&A as a stable discovery surface |
| Cost | unknown |
| Limitations | Search snippets had shown a fuller original post; the retrieved JSON no longer contained that body. Comment claims about Goonj, EcoFlyp Gottigere drop-off, H&M, Share At Doorstep, and Ecocrew were not independently verified |
| Claim tag | community_anecdote |
| Outcome label | anecdote for disposal practices; verified_outcome for the retrieved moderator removal |

Observed moderator comment: low-effort posts include “Questions that can be easily found or answered by popular search engines/search inside r/Bangalore.” Remaining comments described reuse as cleaning cloths, H&M garment recycling with a voucher, Goonj drop-off, and a named textile-recovery drop-off. This is a failed distribution attempt if the goal was a durable public Q&A post.

### F15 — r/ZeroWaste rules and a 2026 moderator sticky reject promotional and market-research posting

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/ZeroWaste/ and https://www.reddit.com/r/ZeroWaste/comments/1rs9djc/attn_marketers_and_sellers_this_community_is_not/ |
| Retrieved | 2026-12-19 |
| Technique | Do not use r/ZeroWaste for product promotion, surveys, or market research |
| Evidence quality | High for retrieved rule and sticky text |
| Reproducibility | High |
| Applicability | G06/G07 channel assessment for a circular-economy project |
| Cost | Free public pages |
| Limitations | Sticky score differed across fetches (250 vs 328); the prohibition text was consistent |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (retrieved community rules) |

Observed sidebar rules: “No greenwashing”; “No surveys or interview requests.” Sticky, posted by a moderator: “This community is not here to provide you or your company with free market advertising/research or to sell us your product or app.” Promotional or research-only participation “will be removed and you will be banned.” Front page on retrieval also displayed that sticky.

### F16 — r/ZeroWaste discussion of end-of-life clothes treats many take-back programs as incomplete or greenwashed

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/ZeroWaste/comments/1lwf594/what_to_do_with_clothes_that_are_truly_at_their/ |
| Retrieved | 2026-12-19 |
| Technique | Separate wearable donation from unwearable textile handling; do not treat recycling claims as verified outcomes |
| Evidence quality | Medium as a dated 117-comment thread; low as environmental-impact measurement |
| Reproducibility | Medium for re-reading; low for verifying downstream textile flows |
| Applicability | G05 claim validation for damaged-clothing content. Not Bengaluru-specific |
| Cost | One commenter cited paid mail-back programs; prices were not independently checked |
| Limitations | US/general audience. Named programs were not audited. Highest-scoring reply favored cutting clothes into rags |
| Claim tag | community_anecdote |
| Outcome label | anecdote |

Observed original post: unwearable clothes “Obviously they can’t be donated,” and take-anything companies “appear to just send the unusable stuff overseas.” A high-scoring research comment called Trashie bags greenwashing and said true fiber-to-fiber recycling infrastructure is limited. Other comments described rags, municipal fabric bins, and eventual landfill. This is contrary evidence to a simple “donate or recycle everything” claim.

### F17 — r/digital_marketing currently functions as a general marketing forum with anti-promotion rules

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/digital_marketing/ |
| Retrieved | 2026-12-19 |
| Technique | Read current rules and front page before treating the community as a local-SEO evidence source |
| Evidence quality | High for retrieved rules and front-page titles; low for local-SEO case evidence |
| Reproducibility | High |
| Applicability | G07: weak current fit for local-service or Bengaluru distribution |
| Cost | Free public page |
| Limitations | Search later found older GBP threads, but those URLs were outside the extra-source cap and are not used as findings |
| Claim tag | verified_source_observation |
| Outcome label | verified_outcome (retrieved page state and rules) |

Observed front-page posts on retrieval were generic marketing tips and workload questions, not local-service case studies. Rules prohibit link posts to blogs/articles/videos, advertising, surveys, and AI-generated posts. Shown counts: 16K / 847.

### F18 — English/Kannada demand, search volumes, and Gudswap seed-query performance were not measured

| Field | Record |
|---|---|
| URL | GOALS.md seed-query note; https://www.reddit.com/r/bangalore/ |
| Retrieved | 2026-12-19 |
| Technique | Keep seed queries labeled as hypotheses |
| Evidence quality | Unavailable for volumes, rankings, or Kannada query demand |
| Reproducibility | n/a |
| Applicability | Prevents invented local demand in later G04/G05 work |
| Cost | n/a |
| Limitations | r/bangalore allows English or Kannada submissions. This packet retrieved English donation threads only. No Search Console, Trends, or keyword tool was used |
| Claim tag | unavailable |
| Outcome label | unavailable |

Observed: community posts used English phrases such as “donate clothes” and “old clothes.” That is language in a few threads, not a verified keyword set or volume. Kannada-language demand remains unmeasured.

### F19 — Community consensus on local SEO, Bengaluru clothes-donation demand, or circular-economy marketing is not established

| Field | Record |
|---|---|
| URL | https://www.reddit.com/r/localseo/ ; https://www.reddit.com/r/bangalore/ ; https://www.reddit.com/r/ZeroWaste/ ; https://www.reddit.com/r/digital_marketing/ |
| Retrieved | 2026-12-19 |
| Technique | Infer community consensus |
| Evidence quality | Unavailable for consensus |
| Reproducibility | n/a |
| Applicability | Prevents over-claiming in later A3 synthesis |
| Cost | n/a |
| Limitations | Four front pages and a bounded thread sample are not a consensus census. Practitioners disagreed on reviews, location pages, schema, and AI tactics |
| Claim tag | unavailable |
| Outcome label | unavailable |

---

## Contrary evidence and failed experiments

| Item | What failed or contradicted a simple tactic | Source | Label |
|---|---|---|---|
| Paid local rank | Official: no way to request or pay for better local ranking | F01 | verified_outcome |
| Fake reviews | Official prohibition; community reports of both punishment and non-enforcement | F03, F07 | policy verified; outcomes anecdote |
| Geotagged GBP photos | Current thread plus published study with mixed/negative metrics | F08, F09 | anecdote / vendor study |
| Swapped city pages | Operator reports 2026 spam-update traffic loss; recovery unfinished | F10 | anecdote |
| Same work, no ranking move | Year-end OP reports months with no movement | F11 | anecdote |
| Structured data as a ranking lever | Official: rich results not guaranteed; one commenter saw no significant impact | F04, F11 | verified docs; anecdote |
| r/bangalore promo posts | Rules ban promotional posts and social links | F12 | verified_outcome |
| Durable donation Q&A | 2026 torn-clothes post removed as low effort | F14 | verified removal; anecdote comments |
| ZeroWaste as a marketing channel | Moderator ban on promotion and market research | F15 | verified_outcome |
| Take-back recycling claims | Community reports overseas shipment, downcycling, or greenwashing | F16 | anecdote |
| Keyword volumes | Seed queries not measured | F18 | unavailable |

---

## Rejected or unsupported tactics (from retrieved sources)

These are documented rejections or unsupported claims, not community votes:

- Buying or incentivizing Google reviews (F03)
- Keyword-stuffed Business Profile names or categories used only as keywords (F02)
- Fabricated or virtual addresses for ineligible listings (F02)
- Doorway or near-duplicate city/service pages (F05, F10)
- Geotagging GBP photos as a reliable ranking tactic (F08, F09)
- Treating LocalBusiness markup as a rich-result or ranking guarantee (F04)
- Using r/bangalore, r/ZeroWaste, r/localseo, or r/digital_marketing as unrestricted promotional channels (F06, F12, F15, F17)
- Treating Gudswap seed queries as verified keywords or volumes (F18)
- Treating one Gudswap Reddit mention as verified operations or demand (F13)

---

## Applicability to named goals

| Goal | What this packet supports | What remains unmeasured |
|---|---|---|
| E02 | Dated official and community records with evidence labels, including failures | Broader community sample; independent verification of named Bengaluru drop-off points |
| E04 | Policy constraints for later local-SEO capability: accurate listings, no fake reviews, no doorway pages, structured data as optional markup | Tool selection is out of scope |
| G04 | Official local-ranking and listing rules; community failure reports on fake reviews, geotags, and city pages | English/Kannada demand; live GBP/directory audit; Justdial/Bing/Apple listing checks |
| G05 | Community questions about donation, damaged clothes, and recycling claims that later content would need to validate | No articles drafted; no keyword volumes |
| G06 | Channel constraints and Bengaluru disposal anecdotes | Partnership feasibility; Medium/LinkedIn/newsletter tests |
| G07 | Retrieved subreddit rules and observed removals | Account audit; posting drafts; any live publication |

---

## Limitations

- Retrieval date is 2026-12-19. Live rankings, GBP dashboards, and Search Console were not accessed.
- old.reddit.com returned HTTP 403. Some HTML thread fetches omitted comments until JSON or a browser session was used.
- Search snippets were used to discover URLs. Snippet-only claims were not treated as findings unless the thread was later retrieved.
- Named Bengaluru organizations, fees, hours, and acceptance rules were not independently verified.
- Extra-source cap excluded several discovered threads from findings.
- No community source was treated as a verified ranking or demand outcome.
- This file is a packet partial. It is not `research/community/findings.md`.

## Blocked work

- old.reddit.com thread mirrors: HTTP 403.
- Kannada-language demand and seed-query volumes: not measured; no approved keyword or Trends collection in this packet.
- Independent verification of Gudswap operations from the single Reddit mention: out of scope and unverified.

## Checks actually run

- Fetched all six required URLs on 2026-12-19.
- Fetched the 12 extra URLs listed above.
- Recorded old.reddit.com 403 and intermittent Reddit HTML limits.
- Read community rules on all four required subreddits.
- Did not implement tools, write findings.md, edit workflow state, modify Gudswap, create accounts, or post.
