---
name: seo-workflow
description: Orchestrates SEO Engine phase execution using bounded task packets, native workers, independent review, persistent STATE.yaml, and acceptance gates. Use when executing or resuming an authorized Phase A or Phase B prompt, updating workflow state, or validating a phase handoff.
---

# SEO workflow orchestrator

Parent session procedure for this repository. Domain scope stays in [GOALS.md](../../../GOALS.md). Phase gates stay in [docs/ROADMAP.md](../../../docs/ROADMAP.md). Requirement IDs stay in [docs/REQUIREMENTS.md](../../../docs/REQUIREMENTS.md). Do not duplicate those files here.

Read [docs/workflow/ORCHESTRATION.md](../../../docs/workflow/ORCHESTRATION.md) for resume, fallback, and gate details. Use [docs/workflow/TASK-TEMPLATE.md](../../../docs/workflow/TASK-TEMPLATE.md) and [docs/workflow/RESULT-TEMPLATE.md](../../../docs/workflow/RESULT-TEMPLATE.md). The execution ledger is [docs/workflow/STATE.yaml](../../../docs/workflow/STATE.yaml).

## Authority

1. User-supplied phase prompt for the current invocation
2. [GOALS.md](../../../GOALS.md)
3. [AGENTS.md](../../../AGENTS.md) and [docs/CODING_GUIDELINES.md](../../../docs/CODING_GUIDELINES.md)
4. Latest [docs/workflow/STATE.yaml](../../../docs/workflow/STATE.yaml), [docs/STATUS.md](../../../docs/STATUS.md), [docs/DECISIONS.md](../../../docs/DECISIONS.md)

The roadmap is not authorization to invent a missing phase prompt. Phase B stays in the separate Gudswap workspace unless a Phase B prompt authorizes work.

## Invocation modes

- **Single phase (default):** execute only the supplied prompt, validate, write the handoff, stop.
- **Authorized sequence:** only when the user supplies multiple ordered prompts and authorizes them in one run. Stop at the first blocking dependency, required approval, exhausted retry, or end of supplied prompts.

Never start the next phase before the current phase passes. Future phases stay `NOT_STARTED` until their prompts are supplied.

## Roles

| Role | Who | Writes |
|---|---|---|
| Orchestrator | Parent session | `docs/workflow/STATE.yaml`, `docs/STATUS.md`, `docs/REQUIREMENTS.md`, `docs/DECISIONS.md`, review records |
| Research worker | `.cursor/agents/seo-research-worker.md` or manual packet | Assigned research artifact paths only |
| Implementation worker | `.cursor/agents/seo-implementation-worker.md` or manual packet | Assigned implementation artifact paths only |
| Independent reviewer | `.cursor/agents/seo-independent-reviewer.md` or manual packet | Review verdict returned to orchestrator; no worker artifacts |

Do not create one agent per tool or URL. Reuse native `explore` / `generalPurpose` only when a custom role is unavailable, and put the role instructions in the packet.

## Phase loop

1. Reload `GOALS.md`, `AGENTS.md`, the actual phase prompt, `STATE.yaml`, `STATUS.md`, and only the artifacts named by the packet. Confirm workspace, prerequisites, and authorization. If the prompt hash changed, revalidate impacted gates.
2. Write bounded task packets before dispatch. Include IDs, acceptance criteria, writable paths, research budget, stop conditions, and excluded actions.
3. Dispatch one fresh-context worker per independent task when native subagents exist. Otherwise emit a copyable packet for a manual fresh session. Do not claim spawning if the Task tool is unavailable.
4. Collect persistent artifacts. Check paths and claims against evidence. Do not treat a worker transcript as the deliverable.
5. Dispatch a fresh-context reviewer with the packet, goal IDs, artifacts, and check evidence. Do not send the worker's full history. The reviewer must inspect artifacts; worker claims are not enough for `PASS`.
6. On actionable failure, return specific findings to the worker. Default maximum: two correction cycles per task. Do not retry an unchanged failed attempt.
7. Update `STATE.yaml`, then `STATUS.md` / `REQUIREMENTS.md` / `DECISIONS.md`, only after checking actual results. The orchestrator is the single writer of workflow state.
8. Stop unless an authorized sequence is in force.

## Parallelism and isolation

- Parallelize independent research when native subagents exist.
- Serialize writes to shared core files and `STATE.yaml`.
- Give each worker exclusive writable paths.
- Use Git worktrees for concurrent code edits only if Git exists and isolation is useful. This workspace may not be a Git repository; serialize writes in that case.

## Status vocabulary

`NOT_STARTED`, `IN_PROGRESS`, `PASS`, `FAIL`, `BLOCKED`. Use a separate readiness/approval flag instead of extra completion states. Never store credentials in state.

## Stop conditions

Stop and wait when: the authorized phase is complete; a mandatory approval is missing; retries are exhausted; a prerequisite is unverified; or the next phase prompt is absent.
