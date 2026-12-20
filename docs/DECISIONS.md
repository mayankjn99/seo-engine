# Decisions

Only actual A0 choices are recorded here. Later phases append decisions; they do not rewrite this log to invent earlier rationale.

## D001 — GOALS.md is the scope contract

- **Status:** accepted
- **Decision:** [GOALS.md](../GOALS.md) is the authoritative project brief. Requirement IDs stay stable. Scope changes require explicit review.
- **Rationale:** A0 must preserve the supplied brief and prevent silent expansion or deletion.
- **Alternatives considered:** summarizing goals only in README; treating later chat instructions as equal to the brief.
- **Reconsider when:** a reviewed scope change is explicitly approved.

## D002 — Use Cursor's harness; do not build a custom runtime

- **Status:** accepted
- **Decision:** agents use the existing Cursor harness, rules, skills and native capabilities. Domain logic stays portable for optional later Pi integration. No custom generic agent runtime, orchestration server or framework is created.
- **Rationale:** `GOALS.md` and `E12` require this. A0 is repository foundation, not agent-platform work.
- **Alternatives considered:** a custom orchestrator service; a generic multi-agent framework.
- **Reconsider when:** a later authorized phase documents a demonstrated need that Cursor's harness cannot meet, and a human approves that change.

## D003 — Defer stack selection until A2–A6

- **Status:** accepted
- **Decision:** A0 does not choose a language, runtime, storage engine, package manager, CLI framework or SEO library.
- **Rationale:** `GOALS.md` requires architecture and implementation choices after validated research. A0 forbids installing dependencies or implementing tooling.
- **Alternatives considered:** scaffolding a default Node or Python project now.
- **Reconsider when:** A6 records an evidence-based architecture decision.

## D004 — Separate the engine repository from Gudswap delivery

- **Status:** accepted
- **Decision:** this repository is the reusable engine workspace. Phase B belongs to a separate Gudswap workspace. `projects/gudswap/` is a documented future location only if project-specific outputs are later stored here. A0 does not modify or deploy Gudswap.
- **Rationale:** `GOALS.md` states that Gudswap is the first use case, not a hardcoded engine dependency, and that Phase B consumes validated engine outputs.
- **Alternatives considered:** implementing Gudswap changes in this repository during bootstrap; hardcoding Gudswap as the engine's only target.
- **Reconsider when:** a Phase B prompt authorizes work, or a later engine phase is explicitly allowed to use Gudswap as a bounded example.

## D005 — Document future directories; do not create empty trees

- **Status:** accepted
- **Decision:** intended locations `research/`, `tools/`, `tests/`, `skills/` and `projects/gudswap/` are documented in [README.md](../README.md). A0 creates `docs/` because the required documents live there. It does not create empty placeholder directories or programs.
- **Rationale:** A0 asks for a minimal documentation structure and forbids speculative scaffolding.
- **Alternatives considered:** creating the full future tree with placeholder files.
- **Reconsider when:** a later phase needs a real directory for actual artifacts or source.

## D006 — Do not initialize Git or commit during A0

- **Status:** accepted
- **Decision:** A0 records that the workspace is not a Git repository and does not run `git init`, commit, push or remote changes.
- **Rationale:** the bootstrap inspection found no Git repository. A0 forbids committing without explicit permission. Initializing Git was not requested.
- **Alternatives considered:** initializing a repository and leaving changes uncommitted; creating an initial commit.
- **Reconsider when:** the user explicitly asks to initialize Git or create a commit.

## D007 — Minimal .gitignore for secrets and later research hygiene

- **Status:** accepted
- **Decision:** add a small [.gitignore](../.gitignore) covering private environment files, credentials, temporary research clones, generated caches, raw crawls and OS junk.
- **Rationale:** A0 allows `.gitignore` updates where justified. No existing ignore rules were present.
- **Alternatives considered:** omitting `.gitignore` until a stack exists.
- **Reconsider when:** a chosen stack needs additional ignore rules, or existing rules conflict with later work.

## D008 — Configure Cursor-native orchestration; do not build a runner

- **Status:** accepted
- **Decision:** A1 adds a project skill, three role definitions, workflow templates and `docs/workflow/STATE.yaml`. The parent session orchestrates. No scheduler, runtime, queue or database is created.
- **Rationale:** A1 and `E12` require Cursor's harness, not a new agent framework.
- **Alternatives considered:** a custom orchestration service; documenting roles only in chat.
- **Reconsider when:** a later authorized phase shows the harness cannot meet a required gate and a human approves a change.

## D009 — Fall back to generalPurpose plus role files when custom Task types are unavailable

- **Status:** accepted
- **Decision:** keep `.cursor/agents/` definitions. In the A1 session, Task `subagent_type` accepted only built-in types, so dry-run workers and reviewers ran as fresh `generalPurpose` sessions with the role file and packet in the prompt.
- **Rationale:** A1 requires actual verification and forbids claiming automatic custom-agent routing that was not observed.
- **Alternatives considered:** claiming custom types worked; skipping native subagents entirely.
- **Reconsider when:** a later session lists the custom agent names as Task types.

## D010 — Orchestrator is the single writer of workflow state

- **Status:** accepted
- **Decision:** workers write only assigned artifact paths. Reviewers return verdicts. The orchestrator writes `STATE.yaml`, `STATUS.md`, `REQUIREMENTS.md` and `DECISIONS.md`.
- **Rationale:** parallel writers would corrupt the ledger and shared governance files.
- **Alternatives considered:** letting workers update state directly.
- **Reconsider when:** a later phase documents a safer concurrent-write mechanism, such as Git worktrees after Git exists.

## D011 — Keep A1 dry-run evidence; do not initialize Git

- **Status:** accepted
- **Decision:** synthetic dry-run packets, results, reviews and summaries stay under `docs/workflow/dry-run/`. A1 does not run `git init` or commit.
- **Rationale:** A1 requires preserved dry-run evidence. Git initialization remains an open A0 decision and was not requested.
- **Alternatives considered:** deleting fixtures after the run; initializing Git to enable worktrees.
- **Reconsider when:** the user asks to initialize Git or archive the dry-run fixtures.

## D012 — Execute A0–A9 as an authorized sequence

- **Status:** accepted
- **Decision:** on 2026-12-19 the user authorized A0–A9 sequentially, including reuse of verified A0/A1. Phase B remains unauthorized.
- **Rationale:** the Engine Run launch message supplied the A2–A9 prompts through `seo-workflow-pack/ALL-PHASE-PROMPTS.md` and authorized continuous execution after each gate.
- **Alternatives considered:** stopping after each phase for a new user prompt.
- **Reconsider when:** the user withdraws sequence authorization or a genuine blocker/approval boundary is reached.

## D013 — Custom Task types are available in this session

- **Status:** accepted
- **Decision:** this session lists `seo-research-worker`, `seo-implementation-worker`, and `seo-independent-reviewer` as Task types. Research workers used the custom research type. Independent reviews that needed hash or live-source checks used `generalPurpose` plus the reviewer role file when the readonly reviewer session could not run those checks.
- **Rationale:** D009 required re-checking custom Task types in later sessions.
- **Alternatives considered:** always using `generalPurpose`.
- **Reconsider when:** a later session no longer lists the custom types.

## D014 — A2 shortlist prefers thin free-path tools

- **Status:** accepted
- **Decision:** A2 shortlists Trafilatura, Crawl4AI, Playwright, SEOnaut, Lighthouse, Lighthouse CI, KeyBERT, sentence-transformers, ZensInk, claude-seo scripts, and extra `scrapinghub/extruct`. OpenSEO is an optional paid adapter. UpgradeSEO, geo-seo-claude, awesome-seo-agent-skills, OctopusOn stub, SerpBear, Firecrawl, and BERTopic are deferred. SEOVerse is rejected. No A2 clone was made.
- **Rationale:** A2 evidence showed paid ranking data, stale or stub repositories, AGPL/self-host risks, and unverified runtime quality. Thin libraries cover the first free-path needs.
- **Alternatives considered:** vendoring OpenSEO or UpgradeSEO as the engine default.
- **Reconsider when:** A5 freezes scope or A7 runtime tests contradict the research shortlist.

## D015 — Freeze a no-paid fixture-first MVP

- **Status:** accepted
- **Decision:** A5 freezes the engine MVP as own-site baseline audit, competitor public content extraction, keyword/topic gap with provenance, content opportunity report, and repeatable validation. Ranking, backlink, local, and GEO stay evidence/access support. Paid indexes and automated collectors are deferred.
- **Rationale:** A2–A4 showed those collectors are not available on a free, policy-safe path.
- **Alternatives considered:** buying Ahrefs/Semrush/Snezzi as the engine default; implementing SERP scrapers.
- **Reconsider when:** credentials or a policy-safe data source are approved, or A7/A8 evidence contradicts the freeze.

## D016 — Python CLI with Node Lighthouse subprocess

- **Status:** accepted
- **Decision:** A6 selects Python 3.11+ as the engine CLI/runtime. Node 22 is used only as a Lighthouse/LHCI subprocess. SEOnaut/Go is not the default. Storage is per-run JSON plus a local file cache. REST, MCP, database, and dashboard are out of MVP scope.
- **Rationale:** the A5 shortlist is mostly Python libraries; Lighthouse is a Node tool; SEOnaut would add Go, MySQL, and a UI.
- **Alternatives considered:** Node-only engine; adopting SEOnaut as the auditor; adding MCP now.
- **Reconsider when:** A7 cannot meet an audit contract with the thin Python checker, or a later phase justifies MCP.

## D017 — Stop after A9; do not start Phase B

- **Status:** accepted
- **Decision:** A9 packages the fixture-first CLI, usage docs, and `docs/integration/GUDSWAP-HANDOFF.md`. Phase B stays unauthorized. The Gudswap repository path is left for the later Gudswap session.
- **Rationale:** the Engine Run launch message authorized A0–A9 only and required a stop after A9.
- **Alternatives considered:** starting B0 from this engine workspace.
- **Reconsider when:** the user separately authorizes Phase B in the Gudswap workspace.
