# A8 — Engine validation

- **Date:** 2026-12-19
- **Role:** seo-implementation-worker
- **Goal IDs:** E11, E12, plus implemented scope E05–E10
- **Mode:** fixture-only. Live public-page checks were not authorized and were not run.
- **Runtime:** `PYTHONPATH=. .venv/bin/python` (Python 3.15.2)

This report records actual fixture commands and outputs. It does not claim ranking, citation, traffic, or lead improvements. Extracted page terms are not verified rankings.

## Baseline before repairs

```bash
PYTHONPATH=. .venv/bin/python -m unittest discover -s tests -v
```

Result: `Ran 24 tests in 11.411s` / `OK`. Classification: `mocked`.

```bash
PYTHONPATH=. .venv/bin/python -m seo_engine run --mode fixture --fixture-dir fixtures --out artifacts/runs/a8-baseline-run
PYTHONPATH=. .venv/bin/python -m seo_engine validate --fixture-dir fixtures --out artifacts/runs/a8-baseline-validate
```

Both exited 0. Baseline `run` wrote access, audit, extract, gap, opportunities, and geo artifacts. It did **not** write `validation-record.json`. Baseline GEO `facts_in_text` was `pass` with detail `Fact file present; human review still required`.

## A7 review notes

| Note | Contract judgment | Action |
|---|---|---|
| `run` does not invoke `validate` | Violates A6 `interfaces.md`: ordered pipeline ends with `validate`. | Repaired. Fixture `run` now calls `validate_fixtures` and writes `validation-record.json`. |
| Robots-skipped private page has empty `main_text` and no `extract_pointer` | Does not violate A5/A6. Schema accepts `main_text` as a string. Empty text is the skip representation. The page body was not fetched, so no extract was invented. | Not repaired. Regression test asserts skip status and absence of private-page text. |
| GEO `facts_in_text` records fact-file presence rather than a text match | Causes a false claim: `kind: facts_in_text` / `result: pass` without searching page text. A5/A6 require facts-in-text checks. | Repaired. Pass now requires a case-insensitive substring match. Missing fact text fails. No page text leaves the check `unavailable`. |

## Repairs and regression tests

Changed:

- `seo_engine/cli.py` — fixture `run` invokes validate; GEO CLI can read audit HTML and optional extract JSON
- `seo_engine/pipeline.py` — GEO receives own-site extract and audit HTML
- `seo_engine/geo.py` — `facts_in_text` matches fact `text`/`claim` against own-site page text

Regression tests: `tests/test_a8_repairs.py`

- `test_run_invokes_validate`
- `test_geo_facts_in_text_matches_page_text`
- `test_geo_facts_in_text_fails_when_absent_from_page`
- `test_robots_skipped_page_does_not_invent_extract`

Post-repair GEO detail from `artifacts/runs/a8-final-run/geo/geo-prompt-log.json`:

```text
Fact text matched in own-site page text: weekday hours, accepted items
```

Mismatch fixture `fixtures/facts-mismatch.json` produced `fail` / `Fact text missing from own-site page text: solar panel recycling`.

## Post-repair commands

```bash
PYTHONPATH=. .venv/bin/python -m unittest discover -s tests -v
```

Result: `Ran 35 tests in 21.809s` / `OK`. Classification: `mocked`.

```bash
PYTHONPATH=. .venv/bin/python -m seo_engine run --mode fixture --fixture-dir fixtures --out artifacts/runs/a8-final-run
```

Exit 0. Wrote pipeline artifacts and `artifacts/runs/a8-final-run/validation-record.json`. Contract checks 1–8 passed. Fixture rerun stable: `pass`. Live smoke: `untested`.

```bash
PYTHONPATH=. .venv/bin/python -m seo_engine validate --fixture-dir fixtures --out artifacts/runs/a8-final-validate
```

Exit 0. Same contract results.

## Benchmark scenarios

Additional fixtures live under `fixtures/benchmark/`. Scenario dumps live under `reports/benchmark-results/`. Tests: `tests/test_a8_benchmarks.py`. All listed scenarios ran on fixtures.

| Scenario | Observed result | Classification |
|---|---|---|
| Expected metadata | Own-site home title `Example Own Site Home`, canonical `https://own.example.test/`, description present | mocked |
| Links | Home extract recorded 2 links: internal `/about` and external competitor guide | mocked |
| Missing canonical | Benchmark audit emitted `html.canonical.missing` for `/missing-canonical` | mocked |
| Duplicate canonical tags | Parser kept the first href `https://bench.example.test/duplicate-canonical`. No `html.canonical.duplicate` issue was emitted | mocked; limitation |
| Canonical mismatch | Default fixture `/copy` emitted `html.canonical.mismatch` | mocked |
| Trailing-slash canonical | `/slash-canonical` did not emit `html.canonical.mismatch` | mocked |
| Redirect | Default `/old-about` and benchmark `/old-home` emitted `html.redirect.chain` | mocked |
| HTTP error | Benchmark `/gone` status 404 emitted `html.status.error` | mocked |
| Missing fixture URL | `/does-not-exist` emitted `html.fetch.failed` | mocked |
| Robots skip | `/private` skipped; extract `fetch_status=skipped_robots`; private body text absent | mocked |
| Competitor overlap / missing terms | Benchmark gap recorded 1 `shared_term` (`benchmark home`) and 16 `competitor_only_term` rows. Default fixture gap recorded 18 competitor-only and 21 own-only terms, and 0 shared terms | mocked |
| Absent provider data | Access without GSC left `paid_rank`, `paid_backlinks`, `geo_collector`, and GSC `unavailable`. Gap `provider_rank_or_volume.present=false`, `item_count=null`. Missing GSC position stayed `null` | mocked |
| False positives | Complete benchmark home did not emit missing title/description/H1/canonical or canonical mismatch. Slash-only canonical difference was not a mismatch | mocked |
| Malformed config | `respect_robots: false` exited 2 | mocked |
| Malformed URL | `not-a-url` exited 3 | mocked |
| Missing gap input | Missing competitors JSON exited 2 | mocked |
| Malformed HTML | Extract exited 0 and did not crash. Title capture included raw tags; `main_text` was empty; `extract_pointer` was written | mocked; limitation |
| Repeatability | Two own-site audits produced the same issue IDs and unavailable field names. Validate rerun contract fields matched | mocked |
| Failure handling | Live audit without `--approve-live-fetch` exited 3. Paid approval still exits 3. GEO `authorized_provider` exits 3. Loopback URL exits 3 | mocked |

False-positive note: the complete benchmark home did receive `html.title.duplicate` and `html.duplicate.content` because `/old-home` reuses the same HTML after a 301. That is duplicate evidence, not a missing-metadata false positive.

## Extracted keywords vs verified rankings

These classes stayed separate:

- Page terms used `data_class: extracted_page_term`. Fixture stub scores are extraction scores, labeled `fixture-stub`. They are not ranks, volume, or difficulty.
- Gap rows kept `volume`, `rank`, and `difficulty` as `null`.
- `provider_rank_or_volume` stayed absent with `paid_provider_absent`.
- Seed phrases stayed `operator_seed_hypothesis`. On the default fixtures all four seeds were `seed_without_page` because seed mapping checks own-site terms and URLs only.
- Fixture GSC rows are labeled `gsc_query_row` and `fixture: true`. The sample position `7.4` is fixture data, not a live ranking measurement. Access register still lists GSC as `unavailable` on the fixture path.
- No synthetic rankings were generated. No SEO improvement was claimed.

Default-fixture competitor extract titles were `Clothes donation guide` and `Textile recycling notes`. Home terms included `accepted items` as an `extracted_page_term`.

## Semantic clustering quality

Gap clusters are first-token buckets of competitor-only phrases, `cluster_kind: term_cluster`. Default fixture clusters:

- `clothes`: clothes donation; clothes donation guide
- `donation`: donation checklist; donation guide
- `recycling`: recycling notes; recycling when
- `textile`: textile recycling; textile recycling notes

This is lexical grouping, not embedding or intent clustering. Live KeyBERT / MiniLM did not run. Cluster quality for real competitor sets remains unmeasured.

## Contract assertions rerun

From `docs/design/acceptance-measurement-plan.md`, fixture validate:

1. Every term row used `extracted_page_term` — pass
2. Gap columns stayed separate; missing volume stayed null — pass
3. Audit listed `field_cwv`, `schema_validation`, `url_inspection`, `index_census` — pass
4. Opportunities cited evidence or were unavailable — pass
5. Access register listed required sources; missing ranks were not stored as 0 — pass
6. GEO observations named provider and date; estimates stayed separate — pass
7. No fabricated rank, volume, or citation counts — pass
8. Rejected tactics did not appear as recommendations — pass
9. Fixture rerun kept contract-critical fields — pass
10. Commands and outputs stored; live smoke labeled untested — pass

Lab metrics came from fixture Lighthouse JSON: LCP 2140 ms, INP 168 ms, CLS 0.03, `data_class: lab_metric`. They are not field CWV.

## Runtime and cost

- Baseline unittest: 11.411s
- Post-repair unittest: 21.809s
- Paid API calls: 0
- Credentialed calls: 0
- Model download: false
- Live fetch: not run

## Limitations

- Fixture success does not prove live extraction quality.
- Live public-page checks, live Lighthouse, live KeyBERT, and Playwright remain untested.
- Duplicate canonical tags are not flagged; the first href is kept.
- Malformed HTML can yield a polluted title and empty main text.
- Default fixture gap had no shared extracted terms; overlap was shown on the benchmark pack.
- Seed-to-page mapping ignores competitor text.
- Term clusters are first-word buckets.
- Facts-in-text is a substring match, not a human claim review.
- Robots-skipped pages keep empty `main_text` and no `extract_pointer`.
- Content decay, field CWV, schema validation, URL Inspection, paid rank/backlinks, and automated GEO collection remain unavailable.
- No ranking, citation, traffic, or lead outcome is claimed.

## Review issues

Resolved in this packet:

- Fixture `run` now invokes validate
- GEO `facts_in_text` now matches page text

Unresolved / not treated as contract defects:

- Robots-skipped extract representation
- Duplicate-canonical detection
- Malformed-HTML extraction quality
- Lexical rather than semantic clustering

## Next action

Independent review of these A8 artifacts against actual fixture outputs. Do not start A9 until that review returns. Live checks still need a later packet with a request budget.
