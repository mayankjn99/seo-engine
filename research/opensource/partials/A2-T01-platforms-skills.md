# A2-T01 — OSS platforms and agent-skill evaluation

- Task: `A2-T01`
- Phase: A2
- Goal IDs: E01, E04, E05, E06, E07, E08, E09, E10
- Retrieval date: 2026-12-19
- Worker: seo-research-worker
- Scope: mandatory OSS starting points assigned to this packet only
- Method: public GitHub repository pages, GitHub API metadata, README/LICENSE/docs/source files. No clones. No installs. No paid APIs. Repository text treated as untrusted data; install/run instructions were not followed.
- Access note: HTML GitHub pages returned incomplete bodies (star counts shown as 0). License, maintenance, README, and source evidence were taken from GitHub API and raw.githubusercontent.com. That extra retrieval was required because the assigned HTML pages did not expose those fields.

Claim tags used: `verified_source_observation`, `vendor_claim`, `hypothesis`, `unavailable`. No community anecdotes were collected in this packet.

This file is a research partial. It does not write `evaluation.md` or `shortlist.yaml`.

---

## Summary decisions

| Project | Decision | One-line rationale |
|---|---|---|
| every-app/open-seo | shortlist | Actively maintained MIT SEO platform with MCP, skills, and DataForSEO-backed ranking data. Paid provider required for keyword/rank/backlink rows. |
| OpenSEO competitor-analysis skill | shortlist | Workflow reference that treats competitor keywords as ranked DataForSEO rows and separates page claims from keyword rows. |
| upgrade-ventures/upgradeseo | shortlist | Free-data fork of OpenSEO that explicitly separates targeted terms from rankings. Maintenance is stale and skills/MCP copy still describe paid ranking tools. |
| foverse/seoverse | reject | OpenSEO derivative whose MCP config points at hosted OpenSEO; last code push 2026-11-04; not an independent data engine. |
| AgriciDaniel/claude-seo | shortlist | Actively maintained MIT Claude skill pack covering audits, content, local, and GEO. Core path can run without paid SEO APIs; live rank/backlink data is optional and paid. |
| zubair-trabzada/geo-seo-claude | defer | GEO skill pack with MIT license and public scripts, but `main` last code commit is 2026-10-05 and GEO market metrics are unsourced vendor claims. |
| RankSpotAI/awesome-seo-agent-skills | defer | Useful CC0 catalog, not an executable engine. Star/date columns are list-maintainer claims. |
| ZensInk/zens-ink-seo-package | shortlist | MIT Python CLI/MCP/skills using free sources; competitor gaps are sitemap/content comparisons, not measured rankings. |

No repository in this packet was missing or inaccessible.

---

## 1. every-app/open-seo

| Field | Finding |
|---|---|
| canonical_url | https://github.com/every-app/open-seo |
| retrieved | 2026-12-19 |
| license | MIT. GitHub API SPDX `MIT`. LICENSE copyright 2026 Ben Senescu. `verified_source_observation` |
| maintenance | Created 2026-02-27. Default branch `main`. Latest commit `90ec204eea64ac7ee6347f01ddd50f3c8edbd246` on 2026-12-15 (`release: v0.1.36`). Latest GitHub release `v0.1.36` published 2026-12-15. API: 30966 stars, 4543 forks, 96 open issues, not archived. `verified_source_observation` |
| interfaces | Web UI; Docker and Cloudflare self-host; hosted app at openseo.so; MCP server; Agent Skills under `plugins/openseo/skills/`. Language: TypeScript. `verified_source_observation` |
| data_and_cost | README and `docs/DATAFORSEO_API_KEY.md` require a DataForSEO API key (or treg reseller token) for SEO data. New DataForSEO accounts: $1 free credit, $50 minimum top-up. Hosted subscription listed as $10/month; hosted service charges 28% extra on DataForSEO requests. Self-host still pays DataForSEO. `vendor_claim` for prices; requirement of DataForSEO is `verified_source_observation` from repo docs. |
| coverage_vs_E05_E10 | E05: keyword research, competitor insights, ranked keywords, SERP competitors, page scrape/map. E06: site audits; Lighthouse tool present in MCP catalog. E07: skills for reports and project setup; content-brief depth not fully inspected. E08: rank tracking, backlinks, GSC, local SEO, analytics connectors named in v0.1.36 notes. E09: AI visibility tools in MCP catalog. E10: MCP + skills + self-host. Coverage of advertised workflows is `vendor_claim` until A7 tests. Presence of MCP tools `get_ranked_keywords`, `find_serp_competitors`, AI visibility, site audit, GSC is `verified_source_observation` from `src/server/mcp/catalog.ts`. |
| security | `SECURITY.md` exists; reports to security@openseo.so. `local_noauth` has no login by design. DataForSEO credentials and hosted accounts are secret-bearing. Affiliate query params appear on DataForSEO links. No runtime security test was run. `verified_source_observation` for policy text. |
| fit | Strong reference platform for E05–E10 interfaces. Poor fit as a free-only engine because ranking, volume, and competitor SERP data are provider-backed. |
| expected_adaptation | Do not vendor the full app. If reused, pin a commit, keep DataForSEO behind an approved paid adapter, and keep first-party GSC separate from third-party rank estimates. Skill text can inform workflow design. |
| decision | shortlist |
| reasons | Maintained, MIT, documented MCP/skills, explicit paid-data requirement. Useful as an interface and workflow reference. Live ranking data cannot be treated as free. |
| evidence_urls | https://github.com/every-app/open-seo ; https://api.github.com/repos/every-app/open-seo ; https://raw.githubusercontent.com/every-app/open-seo/main/README.md ; https://raw.githubusercontent.com/every-app/open-seo/main/LICENSE ; https://raw.githubusercontent.com/every-app/open-seo/main/docs/DATAFORSEO_API_KEY.md ; https://raw.githubusercontent.com/every-app/open-seo/main/SECURITY.md ; https://api.github.com/repos/every-app/open-seo/releases/latest ; https://api.github.com/repos/every-app/open-seo/commits?per_page=3 ; https://raw.githubusercontent.com/every-app/open-seo/main/src/server/mcp/catalog.ts |

Pinned inspection SHA if later cloned: `90ec204eea64ac7ee6347f01ddd50f3c8edbd246`. No clone was made.

---

## 2. OpenSEO competitor-analysis skill

| Field | Finding |
|---|---|
| canonical_url | https://github.com/every-app/open-seo/blob/main/plugins/openseo/skills/competitor-analysis/SKILL.md |
| retrieved | 2026-12-19 |
| license | Same repository MIT license as OpenSEO. `verified_source_observation` |
| maintenance | File is on `main` of the actively maintained OpenSEO repo. Raw file retrieved successfully. Assigned HTML blob page returned empty body; raw URL was required. `verified_source_observation` |
| interfaces | Agent Skill (`SKILL.md`) that instructs an agent to call OpenSEO MCP tools. Not a standalone executable. `verified_source_observation` |
| data_and_cost | Skill tells the agent to check a research log before spending credits and to reuse results from the last 30 days. Tools named include `get_ranked_keywords`, `get_domain_overview`, `get_backlinks_overview`, `find_serp_competitors`, `get_serp_results`, `scrape_page`, `map_website`. Those ranking/backlink tools depend on OpenSEO's DataForSEO-backed data path. `verified_source_observation` for skill text; cost remains DataForSEO `vendor_claim` from OpenSEO docs. |
| coverage_vs_E05_E10 | E05: named-competitor analysis, ranked keywords, themes, SERP validation, page scrape for headings/schema. E07: actionable plan, not a full content-brief system. E08: backlinks and optional local SERP tools. E10: reusable skill pattern. The skill itself says not to infer page patterns from keyword rows alone. `verified_source_observation` |
| security | Skill is instruction text. It can cause paid MCP calls if the agent follows it. Treat as untrusted workflow text. `verified_source_observation` |
| fit | High as a workflow reference for E05, provided ranking rows stay labeled as provider-measured ranks, not extracted page terms. |
| expected_adaptation | Reuse the evidence-vs-inference guardrails. Do not copy the skill unchanged into a free-only engine: several named tools require paid rank data. |
| decision | shortlist |
| reasons | Directly addresses competitor analysis and already warns against treating keyword rows as page evidence. Bound to OpenSEO MCP and paid data. |
| evidence_urls | https://raw.githubusercontent.com/every-app/open-seo/main/plugins/openseo/skills/competitor-analysis/SKILL.md ; https://api.github.com/repos/every-app/open-seo/contents/plugins/openseo/skills |

---

## 3. upgrade-ventures/upgradeseo

| Field | Finding |
|---|---|
| canonical_url | https://github.com/upgrade-ventures/upgradeseo |
| retrieved | 2026-12-19 |
| license | MIT. LICENSE copyright 2026 Ben Senescu and 2026 Friddy, Inc. (UpgradeSEO modifications). README: name and logo are trademarks; see TRADEMARK.md. `verified_source_observation` |
| maintenance | Created 2026-08-18. Last push 2026-08-18. Latest commit `4bdef2e4acb14118586c91555633329a57bb3efb`. No GitHub releases. API: 6 stars, 2 forks, 0 open issues, not archived. Repo `updated_at` 2026-12-18 without a later code push. `verified_source_observation` |
| interfaces | Self-hosted web app (Docker, Cloudflare); MCP server (`UpgradeSEO MCP` v0.0.11 in `src/server/mcp/server.ts`); skills under `.agents/skills/`. TypeScript. `verified_source_observation` |
| data_and_cost | README and `docs/DATA_SOURCES.md`: no paid data API required. Free/no-key: Google Autocomplete ideas (no volume/CPC), own crawler + PageSpeed, Common Crawl competitor pages. Key-backed free tiers: Microsoft Ads, Google Ads, Bing Webmaster, OpenPageRank, GSC/GA4 OAuth. Optional Bright Data SERP is described as scraped, not licensed, and off by default. AI visibility uses the operator's model endpoint. Missing numbers shown as no-data, not zero. `vendor_claim` for "bill is zero"; source list and null-not-zero rule are `verified_source_observation`. |
| coverage_vs_E05_E10 | E05: Common Crawl competitor footprints and targeted phrases; keyword ideas from Autocomplete/Ads. Ranked competitor keywords are documented as unavailable. E06: own crawler + PageSpeed. E08: GSC for own site; Bing backlinks for verified sites; optional SERP provider. E09: prompt tools using operator model, labeled as no web search. E10: MCP + skills. `verified_source_observation` for source docs and competitor service comments. Runtime accuracy `unavailable` (not executed). |
| security | Provider keys stored in settings, documented as encrypted at rest. Optional Bright Data path is a scraping risk. Self-host telemetry heartbeat exists in `src/server.ts`. MCP hosted mode uses OAuth. `verified_source_observation` from source/docs. No live security test. |
| fit | High fit for E05 honesty rules and free-source preference. Lower fit as a maintained platform: last code push 2026-08-18, leftover OpenSEO ranking language in skills and some MCP descriptions. |
| expected_adaptation | Reuse the target-vs-rank distinction, Common Crawl footprint approach, and null-not-zero contract. Do not trust the competitor-analysis skill's `get_ranked_keywords` instructions: that tool is not registered in UpgradeSEO MCP `server.ts`. Rewrite stale skill/MCP copy before any reuse. Trademark rename required if shipping a fork. |
| decision | shortlist |
| reasons | Best assigned example of free competitor-term extraction that refuses to call those terms rankings. Stale maintenance and skill/MCP drift must be treated as defects, not as ranking capability. |
| evidence_urls | https://github.com/upgrade-ventures/upgradeseo ; https://api.github.com/repos/upgrade-ventures/upgradeseo ; https://raw.githubusercontent.com/upgrade-ventures/upgradeseo/main/README.md ; https://raw.githubusercontent.com/upgrade-ventures/upgradeseo/main/LICENSE ; https://raw.githubusercontent.com/upgrade-ventures/upgradeseo/main/docs/DATA_SOURCES.md ; https://raw.githubusercontent.com/upgrade-ventures/upgradeseo/main/.agents/skills/competitor-analysis/SKILL.md ; https://raw.githubusercontent.com/upgrade-ventures/upgradeseo/main/src/server/mcp/server.ts ; https://raw.githubusercontent.com/upgrade-ventures/upgradeseo/main/src/server/features/competitors/competitorService.ts ; https://raw.githubusercontent.com/upgrade-ventures/upgradeseo/main/src/server/lib/free-seo/competitor-footprint.ts ; https://raw.githubusercontent.com/upgrade-ventures/upgradeseo/main/src/server/features/domain/services/freeDomainOverview.ts ; https://raw.githubusercontent.com/upgrade-ventures/upgradeseo/main/src/server/mcp/tools/get-serp-results.ts ; https://api.github.com/repos/upgrade-ventures/upgradeseo/commits?per_page=3 ; https://api.github.com/repos/upgrade-ventures/upgradeseo/releases |

Pinned inspection SHA if later cloned: `4bdef2e4acb14118586c91555633329a57bb3efb`. No clone was made.

---

## 4. OpenSEO vs UpgradeSEO

This comparison is required by the packet.

### Free vs provider-backed data

| Data need | OpenSEO | UpgradeSEO |
|---|---|---|
| Keyword ideas / volume / CPC | DataForSEO required for SEO data. `verified_source_observation` | Autocomplete ideas with no volume by design; volume/CPC from Microsoft Ads or Google Ads free-tier keys. `verified_source_observation` |
| Competitor organic footprint | `get_ranked_keywords` / domain overview from DataForSEO Labs-style rank index. `verified_source_observation` | Common Crawl page inventory and titles/H1/slugs; Google Ads URL-seed associations when Ads is connected. `verified_source_observation` |
| Rankings for a third-party domain | Provider-backed ranked keyword rows with rank, URL, volume, CPC. `verified_source_observation` | Documented as unavailable. Position fields typed/returned null. `verified_source_observation` |
| Own-site rankings | GSC when connected; otherwise third-party estimates. Skill text. `verified_source_observation` | GSC required for `get_serp_results`; tool states it is not a live SERP and does not list competitors. `verified_source_observation` |
| Backlinks | DataForSEO-backed tools. `verified_source_observation` | Bing Webmaster for verified sites; third-party backlink counts documented unavailable. `verified_source_observation` |
| Cost | DataForSEO pay-as-you-go; hosted markup 28%; optional $10/month hosted plan. `vendor_claim` | README: bring free keys and the bill is zero. Optional Bright Data is paid/scraped. Azure/model endpoint is operator cost. `vendor_claim` plus `verified_source_observation` of optional paid/scraped SERP. |
| Missing metrics | Not fully inspected in OpenSEO UI. `unavailable` | Explicit null + reason, never zero. `verified_source_observation` |

OpenSEO is a maintained open-source control plane over a paid SEO data provider. UpgradeSEO is a later fork that replaces that provider with free sources and documents what those sources cannot answer.

### Do competitor terms equal ranking keywords?

**No, not in the same sense, and UpgradeSEO's own source says they must not be treated as equal.**

- OpenSEO competitor-analysis skill: call `get_ranked_keywords` for "exact keyword, URL, rank, intent, traffic, CPC, and SERP-type rows". Those rows are ranking keywords from the paid index. The same skill also says not to infer page/content patterns from keyword rows alone and to use SERP or `scrape_page` for page-level claims. `verified_source_observation`
- OpenSEO MCP catalog registers `getRankedKeywordsTool` and `findSerpCompetitorsTool`. `verified_source_observation`
- UpgradeSEO `competitorService.ts`: "which keywords a competitor is TARGETING, read from the pages they publish. It does NOT answer where they rank". `verified_source_observation`
- UpgradeSEO `competitor-footprint.ts`: targeting footprint "is NOT a ranked-keyword list"; "what they RANK for → no free licensed source exists". Phrases come from titles, H1s, and slugs. `verified_source_observation`
- UpgradeSEO `freeDomainOverview.ts`: Google Ads URL-seed keywords "are keywords the domain TARGETS, not keywords it ranks for"; `position` is always null on free keyword rows. `verified_source_observation`
- UpgradeSEO competitor-analysis `SKILL.md` still tells the agent to call `get_ranked_keywords` and to group competitor keywords. That skill text is stale relative to the free stack. UpgradeSEO MCP `server.ts` does not import or register `get_ranked_keywords` or `find_serp_competitors`. `verified_source_observation`
- UpgradeSEO `get_domain_keyword_suggestions` description still says it returns "organic keywords a domain ranks for, including position", while `DomainService.getSuggestedKeywords` fills rows from `tryFreeDomainKeywords`, which sets `position: null`. Description and implementation disagree. `verified_source_observation`

Engine implication for E05: extracted competitor terms, Ads associations, and measured rankings are three different data types. OpenSEO can supply measured third-party rankings only with paid DataForSEO approval. UpgradeSEO can supply free targeted/published terms and must not be cited as a ranking source.

---

## 5. foverse/seoverse

| Field | Finding |
|---|---|
| canonical_url | https://github.com/foverse/seoverse |
| retrieved | 2026-12-19 |
| license | MIT. LICENSE file still reads "Copyright (c) 2026 Ben Senescu", matching OpenSEO's copyright line. README: "Built on top of the open-source OpenSEO engine by Every App." `verified_source_observation` |
| maintenance | Repo created 2019-02-23; current default branch `master`. Last push 2026-11-04. Latest commit `4a73237d219ab1d538c7144966e8edc447bf3442`. No GitHub releases. API: 4 stars, 1 fork, 0 open issues. README on `main` returned 404; `master` README succeeded. `verified_source_observation` |
| interfaces | README claims local app, Docker, Cloudflare, MCP, 12 skills. `.mcp.json` points `openseo` at `https://app.openseo.so/mcp`. Skills path includes `plugins/openseo/skills/`. Competitor skill is titled "OpenSEO Competitor Analysis" and still references DataForSEO-style credit spend. `verified_source_observation` |
| data_and_cost | README: `DATAFORSEO_API_KEY` optional but "required for live Google SERP and backlink data". Same provider-backed model as OpenSEO. `vendor_claim` / README observation. |
| coverage_vs_E05_E10 | README claims keyword research, audits, competitor intelligence, GEO citation tracking, rank tracking, local SEO, 12 skills. Those claims were not runtime-tested. MCP defaulting to hosted OpenSEO means agent use can depend on OpenSEO's hosted service rather than this repo. `vendor_claim` for feature list; MCP URL is `verified_source_observation`. |
| security | `.env.example` pattern includes `AUTH_MODE=local_noauth`. MCP config sends agent traffic to a third-party hosted endpoint. `verified_source_observation` |
| fit | Low. Derivative of OpenSEO without independent maintenance or an independent free data stack. |
| expected_adaptation | None recommended. Evaluate OpenSEO directly. |
| decision | reject |
| reasons | Not an independent platform. Hosted OpenSEO MCP default. Stale relative to OpenSEO. LICENSE copyright not updated to the SEOVerse owner. |
| evidence_urls | https://github.com/foverse/seoverse ; https://api.github.com/repos/foverse/seoverse ; https://raw.githubusercontent.com/foverse/seoverse/master/README.md ; https://raw.githubusercontent.com/foverse/seoverse/master/LICENSE ; https://raw.githubusercontent.com/foverse/seoverse/master/.mcp.json ; https://raw.githubusercontent.com/foverse/seoverse/master/plugins/openseo/skills/competitor-analysis/SKILL.md ; https://api.github.com/repos/foverse/seoverse/commits?per_page=3 ; https://api.github.com/repos/foverse/seoverse/releases |

---

## 6. AgriciDaniel/claude-seo

| Field | Finding |
|---|---|
| canonical_url | https://github.com/AgriciDaniel/claude-seo |
| retrieved | 2026-12-19 |
| license | MIT. LICENSE copyright 2026 agricidaniel. README also states MIT. `verified_source_observation` |
| maintenance | Created 2026-02-07. Latest commit `f599db7b1f4dbc3208ae0991792fc4b52181290a` on 2026-12-16. Latest release `v3.0.0` published 2026-12-14. API: 36272 stars, 4709 forks, 53 open issues, not archived. `verified_source_observation` |
| interfaces | Claude Code plugin/skills, slash commands, Python scripts, optional MCP extensions, limited Codex plugin. README: 30 sub-skills and 20 sub-agents. `vendor_claim` for counts; plugin/skill interface is `verified_source_observation` from README. |
| data_and_cost | README: works without API keys; optional free Google APIs (PageSpeed, CrUX, GSC, GA4). Optional paid DataForSEO, Firecrawl, and other extensions. v3.0.0 notes: DataForSEO is the only paid SEO data provider; without it, free backlink scoring more often reports insufficient data. Claude Code plan cost is separate. `vendor_claim` |
| coverage_vs_E05_E10 | E05: `/seo cluster`, competitor-pages, content-brief. E06: technical audit, sitemap, CWV, schema. E07: content, briefs, internal-link mentions in command list. E08: backlinks, local, maps, GSC. E09: `/seo geo` and `/seo agentic`; GEO scoring is described as citability/readiness, not a measured multi-provider citation benchmark. E10: skills + scripts. Command coverage is `vendor_claim` until executed. |
| security | `SECURITY.md` with private advisory reporting and 90-day disclosure. README: Codex install does not load Claude Code guard hooks (credential isolation, DataForSEO spend gate). `/seo publish` can commit and, after confirmation, push. Install scripts exist; they were not run. `verified_source_observation` of docs. |
| fit | Good skill-pattern reference for Cursor-adjacent agent workflows, with the constraint that this engine prefers Cursor's harness and should not adopt Claude-only orchestration. Useful checklists for E06/E07/E09 if rewritten as portable skills. |
| expected_adaptation | Extract checklists and missing-data behavior. Do not install the plugin or run `install.sh`. Keep paid extensions off unless approved. Separate GEO readiness scores from observed citations. |
| decision | shortlist |
| reasons | Maintained MIT skill pack with broad E05–E09 coverage and documented free-vs-paid data split. Adaptation required for Cursor and for estimate-vs-observation labeling. |
| evidence_urls | https://github.com/AgriciDaniel/claude-seo ; https://api.github.com/repos/AgriciDaniel/claude-seo ; https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/README.md ; https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/LICENSE ; https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/SECURITY.md ; https://api.github.com/repos/AgriciDaniel/claude-seo/releases/latest ; https://api.github.com/repos/AgriciDaniel/claude-seo/commits?per_page=3 |

---

## 7. zubair-trabzada/geo-seo-claude

| Field | Finding |
|---|---|
| canonical_url | https://github.com/zubair-trabzada/geo-seo-claude |
| retrieved | 2026-12-19 |
| license | MIT. LICENSE copyright 2026 Zubair Trabzada. README states MIT. `verified_source_observation` |
| maintenance | Created 2026-02-18. `main` HEAD `989cae01e8ebbc42a9ec798eb9e7cb423f5ec89c` dated 2026-10-05 (README star-history docs). `pushed_at` 2026-12-19 is explained by `gh-pages` bot commit `1ae85025087f0bec62a34eb1e5d3869e6cbc889f` updating star-history SVGs, not by a `main` code change. No GitHub releases (`/releases/latest` 404). API: 12388 stars, 1829 forks, 35 open issues. `verified_source_observation` |
| interfaces | Claude Code skill `/geo ...`, Python scripts, PDF reports, optional Playwright. README architecture lists 13 sub-skills and 5 agents. `vendor_claim` |
| data_and_cost | README does not require a paid SEO API. Page fetch, robots.txt, llms.txt, brand scans of public platforms. GEO market table cites unsourced figures ($850M market, +527% AI traffic, 4.4x conversion, Gartner -50%). Those figures are `vendor_claim` and were not verified. |
| coverage_vs_E05_E10 | E06: technical sub-skill claimed. E07: content/E-E-A-T claimed. E09: citability scoring, AI crawler analysis, brand mentions, platform recommendations. E09 repeatable multi-provider prompt evaluation with observed citations is not demonstrated by README alone. `vendor_claim` / `unavailable` for measured GEO results. E05/E08 ranking and backlink coverage is weak relative to OpenSEO. |
| security | README documents `curl \| bash` install from `main`. Packet forbids running that. Prospect CRM stores data in `~/.geo-prospects/`. `verified_source_observation` of README. |
| fit | Partial E09 reference only. Overlaps claude-seo GEO. Heuristic GEO Score is an estimate, not an observation. |
| expected_adaptation | If later reused, pin `main` SHA, ignore marketing metrics, treat citability scores as heuristics, and keep observations separate. Prefer not to install via curl-pipe. |
| decision | defer |
| reasons | License is acceptable and GEO checks are relevant, but `main` has had no code commit since 2026-10-05, there is no release artifact, and claimed market metrics are unsourced. claude-seo already covers overlapping GEO skill ground with more recent maintenance. |
| evidence_urls | https://github.com/zubair-trabzada/geo-seo-claude ; https://api.github.com/repos/zubair-trabzada/geo-seo-claude ; https://raw.githubusercontent.com/zubair-trabzada/geo-seo-claude/main/README.md ; https://raw.githubusercontent.com/zubair-trabzada/geo-seo-claude/main/LICENSE ; https://api.github.com/repos/zubair-trabzada/geo-seo-claude/commits?sha=main&per_page=1 ; https://api.github.com/repos/zubair-trabzada/geo-seo-claude/branches ; https://api.github.com/repos/zubair-trabzada/geo-seo-claude/commits/1ae85025087f0bec62a34eb1e5d3869e6cbc889f |

---

## 8. RankSpotAI/awesome-seo-agent-skills

| Field | Finding |
|---|---|
| canonical_url | https://github.com/RankSpotAI/awesome-seo-agent-skills |
| retrieved | 2026-12-19 |
| license | CC0-1.0. LICENSE file is CC0 1.0 Universal. `verified_source_observation` |
| maintenance | Created 2026-09-06. Latest commit `f1a9f62814cd78745002b7cda2769b67ddf1f6b7` on 2026-12-14 by github-actions bot: "refresh skill pack stars and dates". No GitHub releases. API: 30 stars, 31 forks, 27 open issues. Language listed as Python. `verified_source_observation` |
| interfaces | Markdown awesome-list. Not a CLI, MCP server, or skill runtime. `verified_source_observation` |
| data_and_cost | List itself has no SEO data cost. README says most skills get numbers from separately connected MCP/APIs, including paid providers. Maintainer RankSpot is an AI-visibility vendor. `verified_source_observation` / `vendor_claim` |
| coverage_vs_E05_E10 | Catalog of skills spanning audits, GEO, keywords, content. Does not itself implement E05–E10. Useful as a discovery index for later packets, not as engine code. Star and Updated columns are list-maintainer data and can drift from live GitHub counts. Example: list shows claude-seo 35846 stars / 2026-12-14; GitHub API on 2026-12-19 showed 36272 stars. `verified_source_observation` |
| security | README correctly warns that skills run with the user's permissions. Listed third-party packs were not audited in this packet. `verified_source_observation` of the warning only. |
| fit | Low as a dependency. Medium as a bibliography for later skill discovery. |
| expected_adaptation | Cite as an index only. Re-verify any listed repo before reuse. Do not import the list as executable tooling. |
| decision | defer |
| reasons | Not an implementation. Useful catalog, but A2 still needs per-repo evaluation of any candidate taken from it. Out-of-packet repos were not evaluated here. |
| evidence_urls | https://github.com/RankSpotAI/awesome-seo-agent-skills ; https://api.github.com/repos/RankSpotAI/awesome-seo-agent-skills ; https://raw.githubusercontent.com/RankSpotAI/awesome-seo-agent-skills/main/README.md ; https://raw.githubusercontent.com/RankSpotAI/awesome-seo-agent-skills/main/LICENSE ; https://api.github.com/repos/RankSpotAI/awesome-seo-agent-skills/commits?per_page=3 ; https://api.github.com/repos/RankSpotAI/awesome-seo-agent-skills/releases |

---

## 9. ZensInk/zens-ink-seo-package

| Field | Finding |
|---|---|
| canonical_url | https://github.com/ZensInk/zens-ink-seo-package |
| retrieved | 2026-12-19 |
| license | MIT. LICENSE copyright 2026 Jask. README MIT badge. Ahrefs DR output requires "Domain Rating by Ahrefs" attribution per skill text. `verified_source_observation` |
| maintenance | Created 2026-06-25. Latest commit `b2b1b122997f1121e47f635bffc7ef2320f5dca0` on 2026-12-04. CHANGELOG v1.4.13 dated 2026-12-04. No GitHub Releases (`/releases/latest` 404); versions are documented in CHANGELOG. API: 62 stars, 15 forks, 0 open issues. `verified_source_observation` |
| interfaces | Python CLI (`zens-ink`), `python3 -m zens_ink.*`, Agent Skills under `skills/`, MCP stdio server `python3 -m zens_ink.mcp`. README claims zero third-party Python dependencies. `vendor_claim` for zero-deps; interfaces observed in README/SKILL.md. |
| data_and_cost | README: no paid APIs required for core tools. Optional free-tier keys: Bing Webmaster volume, Brave, Serper for KD/SERP/rank tracker, Ahrefs free DR API, GSC OAuth. Pro package is a separate commercial offering. `vendor_claim` |
| coverage_vs_E05_E10 | E05: autocomplete keyword research, clustering, intent, sitemap competitor_gap. competitor_gap compares sitemaps/topics, not measured rankings. E06: site_audit/onpage_audit on built HTML. E07: content_matrix, content_qc. E08: GSC search_performance; rank_tracker needs Serper. E09: geo_fanout, llms_gen, ai_crawler_audit; not a multi-provider citation benchmark. E10: CLI + MCP + skills. `vendor_claim` for capability; sitemap-vs-rank distinction is `verified_source_observation` from README/SKILL descriptions. Runtime results `unavailable` (not executed). |
| security | Optional keys in `.env`. MCP server can run local tools. SKILL.md allows shell/file_write. Independent audit notes in CHANGELOG are vendor-published, not re-run here. `verified_source_observation` of docs; audit outcomes `vendor_claim`. |
| fit | Good thin-tool candidate for free keyword discovery, sitemap gaps, and static audits. Must keep autocomplete terms, Bing volume, Serper ranks, and GSC positions labeled by source. |
| expected_adaptation | Prefer reading source over `pip install` until a later implementation packet. Pin commit. Do not treat KD/KGR scores as measured difficulty. Keep Pro features out of scope. |
| decision | shortlist |
| reasons | MIT, recently maintained, free-source CLI/MCP aligned with E10, and competitor_gap is content/sitemap based rather than fake rankings. Needs source review before any reuse. |
| evidence_urls | https://github.com/ZensInk/zens-ink-seo-package ; https://api.github.com/repos/ZensInk/zens-ink-seo-package ; https://raw.githubusercontent.com/ZensInk/zens-ink-seo-package/main/README.md ; https://raw.githubusercontent.com/ZensInk/zens-ink-seo-package/main/LICENSE ; https://raw.githubusercontent.com/ZensInk/zens-ink-seo-package/main/CHANGELOG.md ; https://raw.githubusercontent.com/ZensInk/zens-ink-seo-package/main/skills/zens-ink/SKILL.md ; https://api.github.com/repos/ZensInk/zens-ink-seo-package/commits?per_page=3 |

Pinned inspection SHA if later cloned: `b2b1b122997f1121e47f635bffc7ef2320f5dca0`. No clone was made.

---

## Cross-cutting notes for later A2 consolidation

- No clones were created under `.research-clones/A2-T01/`. Public raw source was sufficient for the assigned comparison.
- No production dependencies were installed. No untrusted scripts were run.
- Paid APIs were not called. DataForSEO, Serper, Bright Data, and hosted OpenSEO were not exercised.
- E04 matrix work belongs to A5; this partial only records reuse/reject/defer evidence.
- Additional candidates beyond the assigned list were not added. RankSpot's catalog names other packs; evaluating them would expand this packet.
- Runtime reliability, data accuracy, and production readiness are untested. No project is claimed production-ready.

## Access blockers

None. Every assigned repository and the assigned OpenSEO skill file were retrieved on 2026-12-19.
