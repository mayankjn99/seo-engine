# Changelog

## 0.1.0a1 — 2026-12-20

- Package the existing fixture-first CLI for installable alpha distribution.
- Include schemas, fixtures, and the example config in the wheel.
- Keep source-checkout path defaults compatible with the Phase B baseline.
- Add MIT license metadata matching the GitHub repository license.
- Add optional `server` extra and a bounded authenticated fixture API (`GET /healthz`, `GET /v1/capabilities`, `POST /v1/fixture-audit`).
- Add GitHub Actions CI, a 512 MB Docker memory benchmark, and a Render Free blueprint with auto-deploy disabled.

## 0.1.0 — 2026-12-19

- A9 fixture-first CLI baseline used by local Phase B consumption.
