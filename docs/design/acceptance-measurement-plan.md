# A5 — Acceptance measurement plan

- **Task:** A5-T01
- **Phase:** A5
- **Goal IDs:** E04, E11; measurement obligations for E05–E10
- **Synthesis date:** 2026-12-19
- **Role:** seo-implementation-worker
- **Inputs:** `docs/design/scope-decision.md`; `docs/design/capability-matrix.md`; `docs/CODING_GUIDELINES.md`; `GOALS.md` E11
- **Method:** Define how later A7/A8 work will accept or reject the frozen MVP. This plan does not run those checks. A5 created design documents only.

No result claim is allowed without evidence. Optional metrics that cannot be measured stay unknown, not zero. Fixture, live, credentialed, mocked, and post-deployment outcomes stay labeled separately.

---

## What this plan measures

Later phases must show that the MVP contracts hold. They must not show ranking lift, citation lift, or lead lift. Those outcomes need indexing, time, and Phase B measurement windows.

| Gate | Phase | Pass condition |
|---|---|---|
| Design freeze | A5 | Every E ID decided; MVP, deferrals, contracts, no-paid default, and fixture vs live-ready explicit; every GOALS ID preserved; independent review `PASS`. |
| Architecture | A6 | Stack and interfaces chosen against this freeze. No deferred collector added without review. |
| Tools | A7 | Approved MVP slices executable; fixture tests recorded; provenance present; placeholders not described as working. |
| Benchmarks | A8 | Actual fixture results, authorized live results if any, independent review, limitations, regression notes. |
| Portable use | A9 | Documented invocation a later operator can rerun. |

---

## Measurement classes

| Class | Meaning | Who may claim it |
|---|---|---|
| `tested` | Command ran; output recorded | Worker that ran it |
| `untested` | Check named but not run | Anyone; must not be phrased as a pass of the underlying capability |
| `mocked` | Fixture or stub provider | Worker that ran the fixture |
| `post_deployment` | Search, citation, or lead outcome after publish/index | Phase B only, after time windows |
| `n/a` | Check does not apply | With a reason |

A5 document checks in `docs/design/A5-T01.result.yaml` are `tested` only for file-existence and ID-coverage greps. SEO tool behavior remains `untested`.

---

## Fixture-demo acceptance (required)

Each MVP slice needs a fixture pack before live-ready can be claimed.

| Slice | Fixture inputs | Must observe | Fail if |
|---|---|---|---|
| Own-site baseline audit | Sanitized HTML pages, robots.txt, sitemap, optional Lighthouse JSON | Issue IDs, URLs, timestamps; lab metrics only when the Lighthouse fixture is present; `field_cwv`, `schema_validation`, and `url_inspection` marked unavailable | Missing metrics stored as 0; lab CWV labeled field; SEO score treated as rank |
| Competitor extraction | Recorded public-page HTML snapshots | URL, retrieval date, headings, extract, terms labeled `extracted_page_term` | Terms labeled rankings or volume |
| Keyword/topic gap | Fixture own terms, competitor terms, seed hypotheses; optional fixture GSC rows | Separate source columns; seed queries labeled `operator_seed_hypothesis` | Columns merged; missing volume filled with 0 |
| Content opportunity report | Fixture audit + gap | Each opportunity cites evidence IDs; unsupported items unavailable; quality checklist present | Ranking or citation guarantee; magic word-count target |
| Repeatable validation | Same fixtures rerun | Deterministic contract fields where the design requires them; commands and results stored | Second run silently changes provenance or drops unavailable labels |
| Ranking / backlink / local / GEO support | Fixture access register; optional fixture GSC and prompt-log rows labeled fixture | Unavailable sources listed; GEO rows labeled observation or estimate | Invented ranks, backlinks, map-pack positions, or one-day GEO “results” |

Fixture data must be synthetic or sanitized. Raw live crawls are not committed.

---

## Live-ready acceptance (later, only with authorization)

Live-ready is a later claim. A7/A8 may attempt it only when a packet allows a request budget.

| Slice | Live check | Budget rule | Still unavailable without credentials |
|---|---|---|---|
| Own-site audit | Fetch allowed own-site URLs; robots respected | Bounded URL count, timeouts, retries | URL Inspection, field CWV, GSC coverage |
| Competitor extraction | Fetch operator-named public competitor URLs | Same | SERP-discovered competitors |
| Gap and opportunity | Run on live extracts | Same | Volume, difficulty, decay |
| Local support | Audit own-site local pages | Same | Live GBP state, map pack |
| GEO support | Own-site facts-in-text and crawl checks | Same | Multi-provider citation collection |

Credentialed live checks (GSC, GA4, GBP, Bing, CrUX key) need explicit approval. If approval is absent, record `unavailable` and keep the fixture path as the acceptance path.

Paid-provider live checks are out of MVP acceptance unless a later approval adds them as optional adapters. Their absence does not fail MVP acceptance.

---

## Contract assertions A8 must rerun

1. Every E05 term row has exactly one data class from the matrix.
2. Gap reports never present `extracted_page_term` as `gsc_query_row` or `provider_rank_or_volume`.
3. Audit reports list missing field CWV, schema validation, and URL Inspection when those sources were not used.
4. Opportunity rows cite audit or gap evidence, or mark the recommendation unavailable.
5. Access register lists GSC, analytics, GBP, paid rank, paid backlinks, and GEO collector as authorized, unauthorized, or unavailable.
6. GEO logs, if any, name provider and date, and separate mentions, citations, and estimates.
7. No output contains a fabricated rank, volume, difficulty, backlink count, or citation count.
8. Rejected tactics from A3 do not appear as recommendations.
9. Fixture rerun produces the same contract-critical fields.
10. Commands and actual outputs are stored. Skipped checks are labeled.

---

## Baseline and regression

| Item | Baseline | Regression rule |
|---|---|---|
| Fixture audit | First accepted A7/A8 fixture report | Later runs must still emit required fields and unavailable labels |
| Fixture extraction | First accepted extract records | Term class labels remain stable |
| Fixture gap | First accepted gap report | Source columns remain separate |
| Fixture opportunity report | First accepted report | Evidence citations remain present |
| Access register | All optional sources unavailable unless approved | A source cannot flip to populated without a recorded collection |
| Live own-site smoke | Only after authorized fetch | Compare issue IDs and missing-metric labels; do not compare ranks |

Numeric SEO targets are not set in A5. GOALS says set numeric targets after baseline. Gudswap 7/30/60/90-day measurements belong to Phase B and stay `post_deployment`.

---

## What must not be claimed

- That A2–A4 or A5 ran shortlisted tools
- That fixture success proves live extraction quality
- That lab Lighthouse metrics are field CWV
- That extracted competitor terms are ranking keywords
- That seed queries have measured demand
- That a content score predicts citations or rankings
- That a one-day prompt check is a GEO result
- That missing GSC or paid data equals zero traffic, zero links, or zero mentions
- That commercial vendor case studies are engine measurements

---

## Independent review

A5 independent review inspects:

- `docs/design/capability-matrix.md`
- `docs/design/selected-tools.md`
- `docs/design/scope-decision.md`
- `docs/design/acceptance-measurement-plan.md`
- `docs/design/A5-T01.result.yaml`

Reviewer verdict is `PASS`, `FAIL`, or `BLOCKED`. Worker `status_claimed` is not the gate.

A8 independent review later inspects actual tool outputs against this plan.

---

## A5 checks (this packet)

A5 acceptance is documentary:

- Every E ID has a decision: E01, E02, E03, E04, E05, E06, E07, E08, E09, E10, E11, E12
- Every G ID and N01 is preserved as deferred to Phase B: G01, G02, G03, G04, G05, G06, G07, G08, G09, G10, N01
- MVP five slices named
- Ranking, backlink, local, and GEO limited to evidence and access support
- Fixture-demo vs live-ready distinguished
- No-paid default and credential/paid list present
- No architecture lock language that selects a runtime as decided
- Writable paths only

These checks do not substitute for A7/A8 tool tests.

---

## Limitations

- This plan cannot measure live SEO outcomes.
- Tool runtime quality remains unknown until A7.
- Credentialed sources were not opened.
- Phase B measurement windows are out of scope for this repository’s Phase A work.
