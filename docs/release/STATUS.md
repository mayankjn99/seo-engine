# Release status

## Current phase

- **Track:** R0–R7 release foundation (not Phase C)
- **Phase:** R6 — Render deploy, blocked on owner approval
- **R0–R5:** `PASS`
- **R6:** `BLOCKED` until explicit Render create/deploy approval
- **Original checkout:** remains on `main` at `3822e5bf1987e75bd0e24a8bc17a3a19500388d0`
- **Release branch:** `release/foundation`. Observe the live tip with `git rev-parse origin/release/foundation`.
- **Package artifacts:** built from `90acb84224e656fd87bbe17466939167911db527`

## Evidence summary

| Gate | Result |
|---|---|
| R0 baseline and isolation | `PASS` |
| R1 package `0.1.0a1` clean install | `PASS` |
| R2 fixture API, 45 tests | `PASS` |
| R3 512 MB memory | idle 67.54 MiB, peak 72.30 MiB, `PASS` |
| R4 GitHub push and CI | `PASS`; observe the latest successful `ci` run on `release/foundation` |
| R5 Render blueprint | `PASS` as configuration-ready; deploy not approved |
| R6 deploy | `BLOCKED` pending owner approval |
| R7 alpha artifacts | local wheel/sdist prepared; remote release and registry publish `BLOCKED` |

## GitHub

- Repository: https://github.com/mayankjn99/seo-engine
- Visibility: public, owner-approved
- Remote `main` still holds the initial MIT `LICENSE` commit `27d2156d3e8571da5a08446712de387218ce9025`
- Push target: `release/foundation` only; no force-push

## Render

- Blueprint: `render.yaml`
- Plan: one Free web service, 512 MB
- Auto-deploy: off
- CLI validation: unverified; Render CLI is not installed
- Service: not created

## Next

Ask the owner to approve one Free Render web service create/deploy. Do not publish to PyPI or TestPyPI. Do not start Phase C.
