# Operator runbook

Small operating procedure for the fixture-first SEO engine. Phase B Gudswap work stays in the later Gudswap session.

Engine path: `/Users/mayankjain/seo-engine`.

## Before any run

1. Use Python 3.11+.
2. Confirm fixture smoke from [docs/usage.md](../usage.md) exits 0.
3. Keep config secret-free. Credential fields are environment variable names only.
4. Keep `respect_robots` true.
5. Treat extracted terms as page terms. Do not report them as rankings.

## Recommended cadence

| Cadence | Action | Mode |
|---|---|---|
| After engine change | Fixture `unittest` and `seo-engine validate` | fixture |
| Before a consumer session | Fixture `seo-engine run` smoke | fixture |
| When own-site HTML changes | `audit` then `opportunities` | fixture, or live only with approval |
| When the competitor URL list changes | `extract` then `gap` | operator-named URLs only |
| Monthly, or after major copy changes | Manual GEO prompt log | `--geo-mode manual` |
| When an authorized GSC export exists | `access` and optional `gap --gsc` | local file; no browser login from the engine |
| After publication, if Phase B later happens | 7/30/60/90-day measurement | post-deployment; not claimed here |

There is no automated rank-tracking cadence. Rank, volume, backlink index, map-pack, and multi-provider GEO collection remain unavailable on the default path.

## Standard fixture cycle

```bash
cd /Users/mayankjain/seo-engine
PYTHONPATH=. .venv/bin/python -m seo_engine validate --fixture-dir fixtures --out artifacts/runs/operator-validate
PYTHONPATH=. .venv/bin/python -m seo_engine run --mode fixture --fixture-dir fixtures --out artifacts/runs/operator-run
```

Read:

- `audit-report.json` for technical issues and unavailable metrics
- `gap-report.json` for separated source columns
- `opportunity-report.json` for human-reviewed content work
- `access-register.json` for missing sources
- `geo-prompt-log.json` for observations vs estimates
- `validation-record.json` for contract checks

## Manual actions

These stay human-operated:

- Confirm business facts before they enter `facts.json`
- Choose competitor and reference URLs; the engine does not discover them from Google
- Review opportunity titles, internal-link suggestions, and claim checks
- Record GEO observations with provider name and date
- Paste a vendor estimate only into the estimates array, labeled `geo_estimate`
- Export Search Console data outside the engine after approval
- Complete the local listing checklist from official Google Business Profile help
- Approve or reject live fetch, credentials, paid APIs, publication, and deployment

## Actions that require approval

Stop and request approval before:

- `--mode live_public` or `--approve-live-fetch`
- `--mode live_credentialed` or `--approve-credentials`
- `--approve-paid`
- GSC, GA4, GBP, Bing, or CrUX account use
- Model download for live term extraction
- External publication or account creation
- Production deployment or manual network setup
- Any Gudswap code, listing, or content change

`--approve-paid` still exits 3 on the MVP. Paid adapters refuse rather than invent rows.

## What to record

For every consumer run, keep:

- command line
- exit code
- `--out` directory
- execution mode
- unavailable fields
- limitations
- whether live, credentialed, or paid access ran

Label fixture results `mocked`. Label unrun live checks `untested`. Label later search outcomes `post_deployment` only after they exist.

## Stop conditions

Stop and do not invent data when:

- A required input file is missing
- Live fetch lacks approval
- A metric is unavailable
- Facts are unverified
- A recommendation would need a ranking, citation, or traffic guarantee

Phase B does not start from this runbook.
