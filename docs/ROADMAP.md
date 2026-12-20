# Roadmap

Ordered phases from [GOALS.md](../GOALS.md). Each phase is authorized only by its own prompt. Preserve the goalpost, mark missing evidence, record verified artifacts, and stop or retry on failed prerequisites.

Phase B is a separate downstream project in the Gudswap workspace. It consumes validated engine outputs. It is not work to perform in this repository during Phase A.

Engine research may use Gudswap as a bounded representative example only when a phase prompt authorizes that. Do not modify or deploy Gudswap before Phase B.

Engine track A0–A9 is complete. Phase B remains unauthorized and belongs to the separate Gudswap workspace.

## Phase A — Engine

### A0 — Bootstrap

- **Depends on:** supplied `GOALS.md` and an opened `seo-engine` workspace
- **Inputs:** project brief, empty or existing repository state
- **Outputs:** `GOALS.md`, `AGENTS.md`, `README.md`, `docs/CODING_GUIDELINES.md`, `docs/ROADMAP.md`, `docs/REQUIREMENTS.md`, `docs/STATUS.md`, `docs/DECISIONS.md`, justified `.gitignore`
- **Exit gate:** governance, traceability, status, roadmap and verified handoff exist; every requirement ID is traced; no research, dependencies or SEO tooling started
- **Status:** see [STATUS.md](STATUS.md)

### A1 — Orchestration protocol

- **Depends on:** A0 PASS
- **Inputs:** A0 foundation documents and the A1 orchestrator prompt
- **Outputs:** Cursor-native orchestration protocol, bounded task packets, artifact schema, failure/approval handling and review gates
- **Exit gate:** agents can execute later phases through Cursor's harness with explicit packets, artifacts, failure handling and review gates; no generic runtime is implemented
- **Status:** `PASS`

### A2 — OSS repository research

- **Depends on:** A1 PASS
- **Inputs:** A1 protocol, `GOALS.md` reference register, requirement IDs `E01` and related engine needs
- **Outputs:** OSS evaluation with source, license, maintenance, coverage, reliability, interfaces, data accuracy, cost and integration effort; shortlist for any justified deeper inspection
- **Exit gate:** research evidence and shortlist recorded; clones, if any, isolated from production and limited to shortlisted projects
- **Status:** `PASS`

### A3 — Community findings

- **Depends on:** A1 PASS; A2 findings available as context where useful
- **Inputs:** community and industry sources from `GOALS.md`, requirement `E02`
- **Outputs:** community evidence and practical case studies, including failures, with URLs, dates, evidence quality, reproducibility and applicability
- **Exit gate:** anecdote is distinguished from verified outcome; missing or weak evidence is marked
- **Status:** `PASS`

### A4 — Commercial public-feature analysis

- **Depends on:** A1 PASS; A2–A3 context where useful
- **Inputs:** public commercial SEO/GEO material, especially Snezzi; requirement `E03`
- **Outputs:** public-capability analysis, comparable OSS techniques, and explicit limits on undocumented internals
- **Exit gate:** proprietary implementations are not copied; undocumented internals are not claimed
- **Status:** `PASS`

### A5 — Scope and capability matrix

- **Depends on:** A2, A3 and A4 PASS
- **Inputs:** research artifacts and requirement `E04`
- **Outputs:** consolidated capability/requirements matrix; prioritized minimum tooling; buy/reuse/build choices; deferred capability
- **Exit gate:** inclusion and exclusion are justified against evidence; unnecessary capability is deferred
- **Status:** `PASS`

### A6 — Architecture and implementation plan

- **Depends on:** A5 PASS
- **Inputs:** validated research, capability matrix, coding guidelines
- **Outputs:** engine architecture, interfaces and implementation plan, including stack selection based on evidence
- **Exit gate:** architecture and plan are selected after validated research; speculative platform work is excluded
- **Status:** `PASS`

### A7 — Incremental reusable tools

- **Depends on:** A6 PASS
- **Inputs:** approved architecture and scoped requirements `E05`–`E10`
- **Outputs:** incremental reusable tools with tests, source provenance, documented commands, adapters and configuration; reusable skills where justified
- **Exit gate:** only approved scope is implemented; tools are executable; tests and provenance are recorded; placeholder work is not described as working
- **Status:** `PASS`

### A8 — Benchmarks and independent review

- **Depends on:** A7 PASS
- **Inputs:** implemented tools, fixtures, allowed live checks, requirement `E11`
- **Outputs:** baseline, benchmarks, test results, independent review, known limitations, regression checks and a feedback cycle
- **Exit gate:** no result claims without evidence; actual results, fixes and limitations are explicit
- **Status:** `PASS`

### A9 — Portable documentation and downstream handoff

- **Depends on:** A8 PASS
- **Inputs:** verified engine, review findings, requirement `E10` documentation needs and `E12` handoff needs
- **Outputs:** portable usage/integration documentation, reproducible execution instructions and downstream handoff
- **Exit gate:** another workspace can consume validated engine outputs reproducibly; Phase B may start only after this handoff
- **Status:** `PASS`

## Phase B — Gudswap (downstream, separate workspace)

Phase B is not executed from this A0–A9 engine track. Listed here so scope stays separated.

| Phase | Deliverable and exit gate | Status |
|---|---|---|
| B0 | Gudswap facts, repo context, scope and baseline (`G01`) | `NOT_STARTED` |
| B1 | Competitors, keyword/content gaps and local opportunity research (`G02`) | `NOT_STARTED` |
| B2 | Actual site and codebase audit; prioritized evidence and validation strategy (`G03` audit) | `NOT_STARTED` |
| B3 | Technical changes, tests and review (`G03` implementation) | `NOT_STARTED` |
| B4 | Local SEO and legitimate business-listing strategy (`G04`) | `NOT_STARTED` |
| B5 | Complete content drafts and calendar (`G05`) | `NOT_STARTED` |
| B6 | Distribution/social account recommendations and ready-to-review drafts (`G06`, `G07`) | `NOT_STARTED` |
| B7 | GEO/AEO optimization and evaluation (`G08`) | `NOT_STARTED` |
| B8 | Network monitoring proposal only; no installation or tests (`N01`) | `NOT_STARTED` |
| B9 | Independently identified high-value opportunity, validated scope (`G09`) | `NOT_STARTED` |
| B10 | Final verification, measurement plan, gaps, manual tasks and handoff (`G10`) | `NOT_STARTED` |

B8 remains design-only: no VPN install, proxy activation, real network testing or manufactured traffic.
