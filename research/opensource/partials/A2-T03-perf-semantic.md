# A2-T03 — Performance validators and semantic clustering

- **Task:** A2-T03
- **Phase:** A2
- **Retrieval date:** 2026-12-19
- **Role:** seo-research-worker
- **Goal IDs:** E01, E04, E06, E07, E09, E10 (packet); coverage also mapped against E05–E10
- **Method:** Public GitHub API, LICENSE, README, release, commit, and selected source files. No production installs, no untrusted scripts, no paid APIs, no clones.
- **Clone note:** Public source files were sufficient. No isolated clones were created.

Claim tags used: `verified_source_observation`, `vendor_claim`, `hypothesis`, `unavailable`.

GitHub HTML landing pages returned incomplete star counts through the fetch tool. Maintenance, license, and identity claims below use the GitHub REST API and raw repository files instead.

---

## Task contract

**Objective.** Evaluate the six mandatory OSS performance validators and semantic clustering libraries. Identify at most 1–2 extra candidates only if a named capability gap remains in local/GEO monitoring, robots/sitemap audit, or structured-data validation.

**Allowed inputs.** GOALS.md Open-source projects register; A2 prompt; CODING_GUIDELINES.md; assigned GitHub repositories and their license/README/release/issue pages.

**Expected outputs.** This evaluation partial and `A2-T03.result.yaml`.

**Non-goals.** Final A2 `evaluation.md` / `shortlist.yaml`; workflow state edits; production dependency installation; community or commercial research.

---

## Coverage snapshot vs E05–E10

| Project | E05 terms/clusters | E06 audit | E07 planning | E08 local/search | E09 GEO | E10 interfaces |
|---|---|---|---|---|---|---|
| Lighthouse | none | strong lab CWV, SEO, a11y | none | none | partial agentic page checks | CLI, Node module, JSON/HTML/CSV |
| Lighthouse CI | none | repeatable Lighthouse runs | none | none | inherits Lighthouse | CLI, config, optional server |
| Playwright | rendered HTML capture only | rendering, JS pages, mobile emulation | none | none | can render AI-facing pages | JS/Python/.NET/Java library, Test, MCP |
| KeyBERT | keyword/keyphrase extraction | none | brief term lists | none | none | Python API |
| sentence-transformers | embeddings, similarity, clustering | none | semantic similarity | none | prompt/document similarity possible | Python API |
| BERTopic | topic clustering | none | topic maps | none | none | Python API |

None of the six projects is a local-listing, rank-tracking, or multi-provider GEO citation monitor.

---

## 1. GoogleChrome/lighthouse

| Field | Finding |
|---|---|
| canonical_url | https://github.com/GoogleChrome/lighthouse |
| retrieved | 2026-12-19 |
| license | Apache-2.0 |
| decision | **shortlist** |

**maintenance.** `verified_source_observation`: repository is public, not archived, default branch `main`. Latest release `v13.9.1` published 2026-12-19T00:21:35Z. Latest `main` commit `a6af78fa879885587475882d2edf82eee641e5dc` dated 2026-12-19T00:19:01Z with message `v13.9.1 (#17717)`. API `pushed_at` 2026-12-19T00:21:34Z. Open issues+PRs count 384. Stars 31396 at retrieval (popularity only, not a quality claim).

**interfaces.** `verified_source_observation`: README documents Chrome DevTools, Chrome extension, Node CLI, and Node module. CLI categories include `accessibility`, `best-practices`, `performance`, `seo`. Output formats `json`, `html`, `csv`. Requires Node 22 LTS or later per README. Homepage listed by API: https://developer.chrome.com/docs/lighthouse/overview/

**data_and_cost.** `verified_source_observation`: README FAQ states Lighthouse runs locally against a local Chrome install and that report results are never processed or beaconed to a remote server. No paid API is required for a local run. Optional first-run error reporting is documented and can be disabled. Lab metrics use default mobile throttling; they are not field CrUX data.

**coverage_vs_E05_E10.**
- E05: none. Lighthouse does not extract competitor terms or search demand.
- E06: strong partial coverage. `verified_source_observation` from `core/config/default-config.js`: performance metrics include `largest-contentful-paint` (LCP), `interaction-to-next-paint` (INP, weight 0), `cumulative-layout-shift` (CLS). SEO audits include `is-crawlable`, `document-title`, `meta-description`, `http-status-code`, `link-text`, `crawlable-anchors`, `robots-txt`, `hreflang`, `canonical`. Accessibility category is present. Redirects are collected as a hidden performance audit. `robots-txt.js` validates robots.txt syntax and Sitemap directive URL protocol; it does not fetch or validate sitemap XML documents. `seo/manual/structured-data.js` is a manual audit that tells the user to run an external structured-data validator; it does not parse JSON-LD.
- E07: none.
- E08: none.
- E09: partial page-level checks only. Default config includes an `agentic-browsing` category with `llms-txt` and `ard-schema` audits. Category description says it is still under development. This is not citation/mention tracking.
- E10: CLI/Node JSON output is a practical adapter surface.

**security.** Runs a local Chrome against a target URL, so it generates real HTTP traffic to that site. README documents `--extra-headers` including cookies; adapters must keep secrets out of reports. Optional error reporting is a privacy setting. `SECURITY.md` at repo root returned 404 on 2026-12-19 (`unavailable`). Latest release notes mention detecting WAF/rate-limit 403/429 navigation errors.

**fit.** High for E06 lab performance and basic on-page SEO checks. Incomplete for sitemap document audit, automated structured-data validation, field CWV, and GEO monitoring.

**expected_adaptation.** Thin CLI/Node adapter that stores JSON with URL, timestamp, Lighthouse version, form factor, and missing-metric handling. Treat lab LCP/INP/CLS as lab observations. Do not treat Lighthouse SEO score as ranking evidence. Keep structured-data as unavailable unless a separate validator is added later.

**reasons.** Actively maintained, Apache-2.0, official Chrome performance/SEO auditor, JSON output, covers LCP/INP/CLS and robots.txt. Gaps remain for sitemap XML and automated structured data.

**evidence_urls.**
- https://api.github.com/repos/GoogleChrome/lighthouse
- https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/LICENSE
- https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/readme.md
- https://api.github.com/repos/GoogleChrome/lighthouse/releases/latest
- https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/core/config/default-config.js
- https://api.github.com/repos/GoogleChrome/lighthouse/contents/core/audits/seo
- https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/core/audits/seo/robots-txt.js
- https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/core/audits/seo/manual/structured-data.js
- https://api.github.com/repos/GoogleChrome/lighthouse/contents/core/audits/agentic

---

## 2. GoogleChrome/lighthouse-ci

| Field | Finding |
|---|---|
| canonical_url | https://github.com/GoogleChrome/lighthouse-ci |
| retrieved | 2026-12-19 |
| license | Apache-2.0 |
| decision | **shortlist** |

**maintenance.** `verified_source_observation`: public, not archived, default branch `main`. Latest release `v0.18.0` published 2026-12-17T23:11:48Z. Release notes say it upgrades to Lighthouse 13.9.0 and bumps `ws` for GHSA-37g9-w4hg-h9qr. Latest `main` commit `57e41e17dc19fb832a4e43c642cdfca0d30f3899` dated 2026-12-17T23:11:48Z. API `pushed_at` 2026-12-17T23:11:52Z. Open issues+PRs 145.

**interfaces.** `verified_source_observation`: README describes continuous Lighthouse runs, assertions, budgets, and multi-run collection. Architecture doc splits `@lhci/cli` and `@lhci/server`. CLI commands include `collect`, `assert`, `upload`, `autorun`, `healthcheck`, `open`, `wizard`, `server`. Configuration via `lighthouserc.*`, `LHCI_*` environment variables, and CLI flags.

**data_and_cost.** Local Lighthouse runs; no paid API required for collect/assert. Optional LHCI server is self-hosted. Architecture doc says `upload` can send reports to temporary public storage, GitHub status checks, or an LHCI server.

**coverage_vs_E05_E10.** Same measurement surface as Lighthouse, plus repeatable collection and assertions. Useful for E06 regression and E10 repeatable reports. Does not add E05, E07, E08, or E09 capabilities beyond Lighthouse.

**security.** Same browser-to-target traffic as Lighthouse. Temporary public storage upload can expose audit reports; adapters should default to local filesystem storage. v0.18.0 patched a `ws` advisory. Server mode needs authentication review before any later use.

**fit.** High as the repeatable wrapper around Lighthouse. LHCI server is optional and not required for the engine MVP.

**expected_adaptation.** Use `@lhci/cli` collect/assert against fixture or approved URLs. Pin Lighthouse and LHCI versions together. Disable public upload by default. Do not stand up LHCI server unless a later phase needs historical dashboards.

**reasons.** Official companion to Lighthouse, current release, Apache-2.0, supports multi-run variance reduction and assertions. Adds operational surface (CI, upload targets, optional server) that must be constrained.

**evidence_urls.**
- https://api.github.com/repos/GoogleChrome/lighthouse-ci
- https://raw.githubusercontent.com/GoogleChrome/lighthouse-ci/main/LICENSE
- https://raw.githubusercontent.com/GoogleChrome/lighthouse-ci/main/README.md
- https://api.github.com/repos/GoogleChrome/lighthouse-ci/releases/latest
- https://raw.githubusercontent.com/GoogleChrome/lighthouse-ci/main/docs/architecture.md
- https://raw.githubusercontent.com/GoogleChrome/lighthouse-ci/main/docs/configuration.md

---

## 3. microsoft/playwright

| Field | Finding |
|---|---|
| canonical_url | https://github.com/microsoft/playwright |
| retrieved | 2026-12-19 |
| license | Apache-2.0 |
| decision | **shortlist** |

**maintenance.** `verified_source_observation`: public, not archived, default branch `main`. Latest release `v1.66.1` published 2026-12-18T00:10:29Z. Release browser versions: Chromium 161.0.8219.4, Firefox 162.0.1, WebKit 27.2. Latest `main` commit `e9e9edc4517c0c26113861c59b1a0708f7998671` dated 2026-12-19T02:53:28Z. API `pushed_at` 2026-12-19T02:53:30Z. Open issues+PRs 30.

**interfaces.** `verified_source_observation`: README documents Playwright Test, Playwright CLI, Playwright MCP, Playwright Library, and a VS Code extension. Library use cases listed include browser automation scripts, scraping, PDF, screenshots, and mobile device emulation. Languages: JavaScript/TypeScript, Python, .NET, Java. Homepage: https://playwright.dev

**data_and_cost.** Local browser automation. No paid API required. Browser binaries are downloaded by Playwright tooling; this research did not install them.

**coverage_vs_E05_E10.**
- E05: can supply rendered HTML for later term extraction; Playwright itself does not extract keywords or rankings.
- E06: useful for JavaScript rendering, mobile emulation, status/network observation, and screenshots. It is not a Lighthouse replacement and does not compute LCP/INP/CLS by itself.
- E07–E08: none as an SEO product.
- E09: can load pages for later GEO checks; no citation tracking.
- E10: library and optional MCP/CLI surfaces exist. MCP/CLI are extra agent interfaces and should be justified later, not assumed.

**security.** `verified_source_observation`: SECURITY.md directs vulnerability reports to Microsoft Security Response Center and says not to file them as public GitHub issues. Browser automation can execute page JavaScript and reuse `storageState`; adapters must isolate contexts, bound navigation, and avoid storing credentials in artifacts. README install commands were recorded as interface evidence and were not executed.

**fit.** High as the rendering/runtime companion to Lighthouse and as a crawler primitive. Low as a standalone SEO auditor.

**expected_adaptation.** Thin adapter for fetching rendered HTML, status, and selected DOM fields with timeouts and request budgets. Prefer library API over MCP unless A6 justifies MCP. Do not use Playwright to crawl search engines.

**reasons.** Current, Apache-2.0, multi-language, needed for JS-rendered audit and extraction. Complements Lighthouse rather than replacing it.

**evidence_urls.**
- https://api.github.com/repos/microsoft/playwright
- https://raw.githubusercontent.com/microsoft/playwright/main/LICENSE
- https://raw.githubusercontent.com/microsoft/playwright/main/README.md
- https://api.github.com/repos/microsoft/playwright/releases/latest
- https://raw.githubusercontent.com/microsoft/playwright/main/SECURITY.md

---

## 4. MaartenGr/KeyBERT

| Field | Finding |
|---|---|
| canonical_url | https://github.com/MaartenGr/KeyBERT |
| retrieved | 2026-12-19 |
| license | MIT |
| decision | **shortlist** |

**maintenance.** `verified_source_observation`: public, not archived, default branch `master`. Latest GitHub release `v0.9.0` published 2025-02-07T08:57:04Z. Latest `master` commit `68b4c7f87ae7432e230c3924116ba28d70b74ebb` dated 2026-11-25T16:50:09Z (`fix: allow None in stop_words annotations (#281)`). Earlier 2026 commits include Python 3.14 support (2026-08-25) and dropping Python 3.9 (2026-05-13). API `pushed_at` 2026-11-25T16:50:09Z. Open issues+PRs 83. Release cadence is slower than commit cadence.

**interfaces.** `verified_source_observation`: Python library. README shows `KeyBERT().extract_keywords(...)` with `keyphrase_ngram_range`, MMR, and Max Sum diversification. Embedding backends include sentence-transformers, Flair, spaCy, Gensim, USE, and Model2Vec. Optional `KeyLLM` path uses an OpenAI client and API key.

**data_and_cost.** Default path is local embeddings after model download. README advises `all-MiniLM-L6-v2` for English. KeyLLM/OpenAI usage is a paid external API and is out of scope without approval. Lightweight install without PyTorch is documented via Model2Vec.

**coverage_vs_E05_E10.**
- E05: extracts keywords/keyphrases from supplied document text. These are content terms, not measured rankings or search volume.
- E06–E09: none.
- E10: Python API; no official CLI/MCP observed in the README.

**security.** Local NLP on supplied text. First model download contacts Hugging Face or another model host. KeyLLM would send document text to an LLM provider; that path should stay disabled. No `SECURITY.md` was fetched in this budget.

**fit.** High for E05 page-term extraction after HTML is already obtained. Must be labeled as extracted terms.

**expected_adaptation.** Python adapter: input cleaned page text, output keyword list with scores, model name, and extraction date. Disable KeyLLM. Pin embedding model. Do not present KeyBERT scores as keyword difficulty or rank.

**reasons.** MIT, maintained through 2026, simple interface, directly supports E05 term extraction. Depends on an embedding backend.

**evidence_urls.**
- https://api.github.com/repos/MaartenGr/KeyBERT
- https://raw.githubusercontent.com/MaartenGr/KeyBERT/master/LICENSE
- https://raw.githubusercontent.com/MaartenGr/KeyBERT/master/README.md
- https://api.github.com/repos/MaartenGr/KeyBERT/releases/latest
- https://api.github.com/repos/MaartenGr/KeyBERT/commits?per_page=5

---

## 5. UKPLab/sentence-transformers (canonical now huggingface/sentence-transformers)

| Field | Finding |
|---|---|
| canonical_url | https://github.com/huggingface/sentence-transformers |
| assigned_url | https://github.com/UKPLab/sentence-transformers |
| retrieved | 2026-12-19 |
| license | Apache-2.0 |
| decision | **shortlist** |

**canonical URL change.** `verified_source_observation`: GitHub API request for `UKPLab/sentence-transformers` returned `full_name` `huggingface/sentence-transformers` and `html_url` `https://github.com/huggingface/sentence-transformers`. README states the project was originally developed by the UKP Lab at TU Darmstadt and is now maintained at Hugging Face. Assigned URL remains a valid redirect/alias.

**maintenance.** Public, not archived, default branch `main`. Latest release `v6.3.0` published 2026-11-11T14:45:45Z. Latest `main` commit `4144e499e9225d5b81a8c9033ce7301bba554f95` dated 2026-12-18T17:00:06Z. API `pushed_at` 2026-12-18T17:00:07Z. Open issues+PRs 1370. README names maintainer Tom Aarsen at Hugging Face.

**interfaces.** `verified_source_observation`: Python library. README documents `SentenceTransformer.encode`, similarity, `CrossEncoder` rerank, sparse encoders, and multi-vector encoders. Application examples include semantic search, semantic textual similarity, clustering, and paraphrase mining. Docs: https://www.sbert.net

**data_and_cost.** Local inference after model download. README lists 15,000+ pretrained models on Hugging Face (`vendor_claim` for the count as presented on the README). Optional `hf auth login` is documented for higher Hub rate limits and gated models. No paid API is required for public models. GPU is optional.

**coverage_vs_E05_E10.**
- E05: embedding backbone for KeyBERT/BERTopic; clustering and similarity can support topic grouping and near-duplicate detection. Not a keyword-rank or demand source.
- E06: none directly; embeddings could later help duplication checks (`hypothesis`).
- E07: semantic similarity can support content comparison (`hypothesis`).
- E08: none.
- E09: embeddings/rerankers could compare prompt answers to source pages (`hypothesis`); this is not citation tracking.
- E10: Python API.

**security.** Model downloads execute remote model code only if a chosen model requires it; prefer trusted model IDs and pin revisions in later implementation. README install/login instructions were not executed. Large dependency stack (PyTorch, transformers).

**fit.** High as the shared embedding dependency for KeyBERT and BERTopic, and for clustering/similarity. Heavyweight if the engine only needs one English MiniLM model.

**expected_adaptation.** Pin `sentence-transformers` and one default model revision. Cache models locally. Use CPU MiniLM unless later evidence requires larger models. Keep provider replacement possible (Model2Vec is already mentioned by KeyBERT).

**reasons.** Canonical project moved to Hugging Face, Apache-2.0, actively released, required by the other semantic tools. Record the URL change; do not treat UKPLab as a separate project.

**evidence_urls.**
- https://api.github.com/repos/UKPLab/sentence-transformers
- https://api.github.com/repos/huggingface/sentence-transformers
- https://raw.githubusercontent.com/huggingface/sentence-transformers/main/LICENSE
- https://raw.githubusercontent.com/huggingface/sentence-transformers/main/README.md
- https://api.github.com/repos/huggingface/sentence-transformers/releases/latest
- https://api.github.com/repos/huggingface/sentence-transformers/commits?per_page=1

---

## 6. MaartenGr/BERTopic

| Field | Finding |
|---|---|
| canonical_url | https://github.com/MaartenGr/BERTopic |
| retrieved | 2026-12-19 |
| license | MIT |
| decision | **defer** |

**maintenance.** `verified_source_observation`: public, not archived, default branch `master`. Latest GitHub release `v0.17.4` published 2025-12-03T14:22:33Z. Latest `master` commit `9036123c97aaa9a6cc4bec4a6db1a7caf9209df6` dated 2026-08-27T14:19:42Z (Python 3.14 support). API `pushed_at` 2026-12-18T16:59:17Z. Public events show a 2026-12-17 push to branch `v1.0-agentic-core`, not to `master`. Open issues+PRs 485. `master` is quieter than Lighthouse/Playwright/sentence-transformers.

**interfaces.** `verified_source_observation`: Python library. README documents `BERTopic().fit_transform(docs)`, topic info, document info, save/load, and modular stages: embedding, dimensionality reduction, clustering, tokenization, c-TF-IDF, representation. Default stack named in README: sentence-transformers, UMAP, HDBSCAN, c-TF-IDF. Optional OpenAI representation requires an API key. Docs: https://maartengr.github.io/BERTopic/

**data_and_cost.** Local modeling after embedding-model download. Optional LLM labeling is paid and out of scope. GPU/cuML is optional for large corpora.

**coverage_vs_E05_E10.**
- E05: topic clustering and interpretable topic terms from a document set. Useful for content grouping after pages are extracted. Not rankings or demand.
- E07: topic maps could inform briefs (`hypothesis`).
- E06, E08, E09: none.
- E10: Python API.

**security.** Same model-download considerations as sentence-transformers. Optional OpenAI representation would send corpus text off-box. UMAP/HDBSCAN add native/scientific dependencies. 485 open issues+PRs is a maintenance load signal, not a defect proof.

**fit.** Medium for later E05 clustering. Higher complexity than KeyBERT for an MVP. Default branch activity is acceptable but not current-week. A lighter clustering path on sentence-transformers may be enough until A5/A6.

**expected_adaptation.** If later selected: pin BERTopic, embedding model, UMAP, and HDBSCAN; treat topic `-1` as outliers; label outputs as content clusters. Keep LLM representations disabled.

**reasons.** MIT and capable of topic clustering, but heavier stack, slower `master` cadence, large open-issue count, and not required if KeyBERT plus sentence-transformers cover the first E05 slice. Defer rather than reject.

**evidence_urls.**
- https://api.github.com/repos/MaartenGr/BERTopic
- https://raw.githubusercontent.com/MaartenGr/BERTopic/master/LICENSE
- https://raw.githubusercontent.com/MaartenGr/BERTopic/master/README.md
- https://api.github.com/repos/MaartenGr/BERTopic/releases/latest
- https://api.github.com/repos/MaartenGr/BERTopic/commits?per_page=5
- https://api.github.com/repos/MaartenGr/BERTopic/events?per_page=5

---

## Extra candidates

No extra projects were added.

Named gaps after inspecting the six assigned repositories:

1. **Sitemap document audit.** Lighthouse validates robots.txt, including Sitemap directive URL syntax, and does not fetch or validate sitemap XML. Gap remains.
2. **Automated structured-data validation.** Lighthouse `structured-data` is a manual audit that points to Google documentation. Gap remains.
3. **Local/GEO monitoring.** None of the six projects tracks local listings, reviews, or multi-provider AI citations. Lighthouse agentic audits (`llms-txt`, `ard-schema`) are experimental page checks, not monitoring.

Extras were not added because:

- The gaps are real, but this packet’s extras are optional and limited.
- A2’s mandatory register already assigns crawler/extraction projects to A2-T02 (`seonaut`, `crawl4ai`, `firecrawl`, `trafilatura`) and GEO/agent-skill projects to A2-T01 (`geo-seo-claude` and related). Adding extras here would duplicate those evaluations.
- GOALS.md already lists public validators `https://validator.schema.org/` and `https://search.google.com/test/rich-results` as research inputs, not OSS dependencies.

**Hypothesis:** sibling A2 packets should close or confirm the sitemap, structured-data, and local/GEO gaps. If they do not, A5 should record those capabilities as build-or-defer rather than expanding this shortlist.

---

## Shortlist recommendation from this packet only

| Decision | Projects |
|---|---|
| shortlist | Lighthouse, Lighthouse CI, Playwright, KeyBERT, sentence-transformers |
| defer | BERTopic |
| reject | none |
| extras | none |

This is a packet-level recommendation, not the phase shortlist.

---

## Limitations

- Runtime behavior was not tested. No installs, no Lighthouse runs, no model downloads.
- GitHub `open_issues_count` includes pull requests.
- HTML GitHub pages were incomplete; API/raw files were used.
- Lighthouse `SECURITY.md` was not found at repo root.
- Field CWV / CrUX was not evaluated; Lighthouse lab metrics are not field data.
- BERTopic `pushed_at` reflects a non-`master` branch push.
- sentence-transformers issue volume was not triaged.

## Access blockers

None. All six assigned repositories were publicly accessible on 2026-12-19.
