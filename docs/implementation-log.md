# A7 implementation log

- **Date:** 2026-12-19
- **Role:** seo-implementation-worker
- **Scope:** A7-T01 through A7-T11, approved MVP only
- **Runtime used for verification:** Homebrew Python 3.15.2 in `.venv`

## License and install review

PyPI metadata retrieved 2026-12-19:

| Package | Version | License | Installed |
|---|---|---|---|
| jsonschema | 4.26.0 | MIT | yes, with format-nongpl extras |
| trafilatura | 2.4.0 | Apache-2.0 | yes |
| extruct | 0.18.0 | BSD | yes |
| keybert | 0.9.0 | MIT | no; fixture stub used |
| sentence-transformers | 6.3.0 | Apache-2.0 | no; no model download |
| playwright | 1.66.1 | Apache-2.0 | no |
| lighthouse | 13.9.1 | Apache-2.0 | Node binary absent |

Install command:

```bash
/opt/homebrew/bin/python3.15 -m venv .venv
.venv/bin/pip install 'jsonschema[format-nongpl]==4.26.0' 'trafilatura==2.4.0' 'extruct==0.18.0'
```

`pip install -e .` failed in the sandbox with `Operation not permitted` writing the editable finder. Tests ran with `PYTHONPATH`.

SEOnaut issue concepts were mapped to engine-owned IDs (`html.title.missing`, `html.canonical.mismatch`, and similar). The SEOnaut app was not installed.

## Commands and actual results

### Help

```bash
PYTHONPATH=. .venv/bin/python -m seo_engine --help
```

Listed `fetch`, `extract`, `audit`, `gap`, `opportunities`, `access`, `geo`, `validate`, and `run`. Exit 0.

### Unit tests

```bash
PYTHONPATH=. .venv/bin/python -m unittest discover -s tests -v
```

First run: 24 tests, 1 failure (`test_geo_fixture` asserted the substring `geo result`, which appears in the honest limitation “not a GEO result”). After correcting the assertion:

```
Ran 24 tests in 11.327s
OK
```

Classification: fixture tests `mocked`; live fetch, live Lighthouse, live KeyBERT, and Playwright `untested`.

### Fixture pipeline

```bash
PYTHONPATH=. .venv/bin/python -m seo_engine run --mode fixture --fixture-dir fixtures --out artifacts/runs/demo-run
```

Exit 0. Wrote `artifacts/runs/demo-run`.

Observed:

- Trafilatura 2.4.0 extracted competitor main text (617 characters on the guide page)
- Term rows used `extracted_page_term`; fixture stub model name `fixture-stub`
- extruct 0.18.0 extracted JSON-LD and other syntaxes; validation stayed `not_validated`
- Audit unavailable listed `field_cwv`, `schema_validation`, `url_inspection`, `index_census`
- Lab metrics came from fixture Lighthouse JSON: LCP 2140 ms, INP 168 ms, CLS 0.03, `data_class: lab_metric`
- Gap columns present except `provider_rank_or_volume`

### Validate rerun

```bash
PYTHONPATH=. .venv/bin/python -m seo_engine validate --fixture-dir fixtures --out artifacts/runs/demo-validate
```

Exit 0. Wrote `validation-record.json`. Live smoke recorded as `untested`.

### Negative cases covered by tests

- Malformed config / `respect_robots: false` → exit 2
- robots.txt disallow skips `/private`
- missing fixture URL recorded as `missing_fixture`
- `127.0.0.1` refused → exit 3
- live fetch without approval → exit 3
- `--approve-paid` → exit 3, no invented ranks
- `--geo-mode authorized_provider` → exit 3

## Limitations

- Live public fetch was not authorized and was not run.
- Lighthouse CLI is not on PATH. Chrome.app exists, but live lab metrics were not collected. Fixture JSON supplied lab rows.
- KeyBERT and sentence-transformers were not installed. Fixture term scores are stub extraction scores.
- Playwright is not installed. Fixture HTML is treated as already captured.
- MiniLM revision is unpinned because no model was loaded.
- Editable install did not complete in the sandbox; invocation used `PYTHONPATH`.
- No ranking, citation, or traffic outcome is claimed.

# A8 evaluation log

- **Date:** 2026-12-19
- **Role:** seo-implementation-worker
- **Scope:** A8 evaluation and feedback; fixture-only
- **Runtime:** `PYTHONPATH=. .venv/bin/python` (Python 3.15.2)

## Baseline

```bash
PYTHONPATH=. .venv/bin/python -m unittest discover -s tests -v
```

`Ran 24 tests in 11.411s` / `OK`.

```bash
PYTHONPATH=. .venv/bin/python -m seo_engine run --mode fixture --fixture-dir fixtures --out artifacts/runs/a8-baseline-run
PYTHONPATH=. .venv/bin/python -m seo_engine validate --fixture-dir fixtures --out artifacts/runs/a8-baseline-validate
```

Both exited 0. Baseline `run` did not write `validation-record.json`. Baseline GEO `facts_in_text` passed on fact-file presence.

## A7 note decisions

- Repaired: fixture `run` now invokes `validate` (A6 pipeline contract).
- Repaired: GEO `facts_in_text` now matches fact text in own-site page text (false pass on file presence).
- Not repaired: robots-skipped empty `main_text` with no `extract_pointer`. Schema accepts a string `main_text`; skip does not invent private-page text.

## Post-repair

```bash
PYTHONPATH=. .venv/bin/python -m unittest discover -s tests -v
```

`Ran 35 tests in 21.809s` / `OK`.

```bash
PYTHONPATH=. .venv/bin/python -m seo_engine run --mode fixture --fixture-dir fixtures --out artifacts/runs/a8-final-run
PYTHONPATH=. .venv/bin/python -m seo_engine validate --fixture-dir fixtures --out artifacts/runs/a8-final-validate
```

Both exited 0. `run` wrote `validation-record.json`. GEO detail: `Fact text matched in own-site page text: weekday hours, accepted items`.

Benchmark fixtures: `fixtures/benchmark/`. Results: `reports/benchmark-results/`. Report: `reports/engine-validation.md`.

Live public-page checks were not authorized and were not run. Extracted terms stayed `extracted_page_term`. Gap rank/volume/difficulty stayed null. No SEO improvement is claimed.

## Remaining limitations

- Duplicate canonical tags keep the first href and are not flagged.
- Malformed HTML can pollute titles and leave empty main text.
- Clusters are first-word buckets.
- Live Lighthouse, KeyBERT, Playwright, and live fetch remain untested.

