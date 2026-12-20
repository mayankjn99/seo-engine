---
name: seo-engine
description: Invokes the fixture-first SEO Engine CLI and reads JSON reports. Use when a later workspace needs audit, extract, gap, opportunity, access, or GEO artifacts without copying engine internals.
---

# SEO Engine CLI skill

Thin invocation skill. The engine lives at `/Users/mayankjain/seo-engine`. Do not vendor `seo_engine/` into a consumer repository. Do not start Phase B from this skill.

Read [docs/usage.md](../../docs/usage.md) and, for Gudswap, [docs/integration/GUDSWAP-HANDOFF.md](../../docs/integration/GUDSWAP-HANDOFF.md).

## Invoke

```bash
cd /Users/mayankjain/seo-engine
PYTHONPATH=. .venv/bin/python -m seo_engine run --mode fixture --fixture-dir fixtures --out artifacts/runs/skill-smoke
```

If `.venv/bin/seo-engine` exists after `pip install -e .`, that console script is equivalent.

## Rules

- Default to `--mode fixture`.
- Live fetch needs `--approve-live-fetch` and a packet that authorizes it.
- Keep config secret-free.
- Read JSON from `--out`. Treat `extracted_page_term` as page terms.
- Leave missing metrics `null` or `unavailable`.
- Do not invent rankings, citations, traffic, or Gudswap facts.
