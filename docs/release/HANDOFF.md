# Release handoff

Alpha preview. Not production-ready. Phase C is not started.

## GitHub

- URL: https://github.com/mayankjn99/seo-engine
- Visibility: public
- Default branch: `main` at `27d2156d3e8571da5a08446712de387218ce9025` (MIT `LICENSE` only)
- Release branch: `release/foundation`
- License: MIT

## Package

- Name: `seo-engine`
- Version: `0.1.0a1`
- Local install from a built wheel:

```bash
python3 -m venv .venv
.venv/bin/pip install seo_engine-0.1.0a1-py3-none-any.whl
.venv/bin/seo-engine --help
.venv/bin/seo-engine run --mode fixture --out artifacts/runs/demo-run
```

- Remote source install, using the owner's existing GitHub auth:

```bash
python3 -m pip install "seo-engine @ git+https://github.com/mayankjn99/seo-engine.git@release/foundation"
```

- Optional server extra: `pip install "seo-engine[server] @ git+https://github.com/mayankjn99/seo-engine.git@release/foundation"`
- PyPI / TestPyPI: not published
- Remote GitHub release: not created

## CI and memory

- Release branch tip: observe `origin/release/foundation` at review time
- Package artifacts: built from `90acb84224e656fd87bbe17466939167911db527`
- Latest CI: observe the latest successful `ci` run on `release/foundation`
- R3 local 512 MB Docker measurement: idle 67.54 MiB, peak 72.30 MiB

## Render

- Blueprint: `render.yaml`
- Plan: Free, 512 MB, one web service
- Auto-deploy: off
- Status: not created; owner approval required
- URL: none

## Capabilities

- Local CLI fixture pipeline
- Optional authenticated fixture API: `/healthz`, `/v1/capabilities`, `/v1/fixture-audit`

## Limitations

- Hosted API is fixture-only
- Live fetch is untested and approval-gated
- Rankings, volume, backlinks, and field Core Web Vitals remain unavailable on the default path
- Free Render services can sleep and lose local disk
- Alpha is not a production service

## Rollback

- GitHub: leave `main` unchanged; revert or stop using `release/foundation`
- Render: no service exists yet; first failed deploy would be suspended after approval
- Package registry: nothing published

## Deferred

- Render create/deploy
- Remote GitHub release and tag push
- TestPyPI and PyPI
- Phase C

## Phase B baseline

Original engine checkout remains on `main` at `3822e5bf1987e75bd0e24a8bc17a3a19500388d0`. This release track did not modify Gudswap.
