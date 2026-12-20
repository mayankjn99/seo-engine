# Orchestration

This is the execution and resume guide for the SEO Engine workflow. Scope remains in [GOALS.md](../../GOALS.md). Gates remain in [ROADMAP.md](../ROADMAP.md). IDs remain in [REQUIREMENTS.md](../REQUIREMENTS.md). The parent-session procedure is the project skill `.cursor/skills/seo-workflow/SKILL.md`.

This layer configures Cursor's harness. It is not a scheduler, runtime, queue, or agent framework.

## Files

| Path | Role |
|---|---|
| `.cursor/skills/seo-workflow/SKILL.md` | Orchestrator procedure |
| `.cursor/agents/seo-research-worker.md` | Research worker |
| `.cursor/agents/seo-implementation-worker.md` | Design/implementation worker |
| `.cursor/agents/seo-independent-reviewer.md` | Independent reviewer (`readonly: true`) |
| [TASK-TEMPLATE.md](TASK-TEMPLATE.md) | Bounded input packet |
| [RESULT-TEMPLATE.md](RESULT-TEMPLATE.md) | Worker result and review contract |
| [STATE.yaml](STATE.yaml) | Execution ledger |
| [prompts/](prompts/) | Stored copies of supplied phase prompts |

Path mapping: A0 already uses `docs/` for governance. Workflow records live under `docs/workflow/`. Future research, tools, and tests stay in the locations named by [README.md](../../README.md).

## Native harness and fallback

Installed-session capabilities used by A1:

- Native subagents via the parent Task tool
- Project skills in `.cursor/skills/<name>/SKILL.md`
- Project subagents in `.cursor/agents/<name>.md` with YAML frontmatter (`name`, `description`, `model`, `readonly`)

If a later session cannot spawn subagents, do not invent a runner. Write the completed task packet to the assigned path and execute it in a fresh manual session. Record `native_spawn: unavailable` in `STATE.yaml`.

If custom `.cursor/agents/` names are not listed as Task `subagent_type` values, spawn a native `generalPurpose` worker and paste the matching role file plus packet into the prompt. Record that fallback. Do not claim automatic custom-agent routing unless it was observed.

A1 verification on 2026-12-19: native Task subagents were available; custom names `seo-research-worker`, `seo-implementation-worker`, and `seo-independent-reviewer` were rejected as Task types in that session. Dry-run workers and reviewers therefore used `generalPurpose` plus the role files. Later sessions should re-check whether custom types are listed before claiming automatic routing.

Reviewer `readonly: true` means the reviewer returns a verdict; the orchestrator writes the review file.

## Resume

1. Ignore prior chat memory.
2. Read `GOALS.md`, `AGENTS.md`, the stored phase prompt, `STATE.yaml`, `STATUS.md`, and only artifacts named by unfinished tasks.
3. Compare the stored prompt hash with the supplied prompt. If they differ, revalidate impacted gates before reusing results.
4. Continue from `next_action`. Do not restart `PASS` tasks unless their inputs changed.
5. Keep A2+ `NOT_STARTED` until those prompts are supplied.

## Sequential execution

Default order: A0 → A1 → A2 → A3 → A4 → A5 → A6 → A7 → A8 → A9. Phase B0–B10 is a separate Gudswap workflow.

Single-phase mode is the default. After the current phase handoff, stop.

## Gates

A task passes only when mandatory artifacts exist, acceptance criteria are met, evidence is present, and scope is respected.

A phase passes only when its prompt exit gate is met and independent review has inspected the artifacts. Allowed unknowns must be explicit. Missing mandatory results are `FAIL` or `BLOCKED`.

Correction: at most two cycles per task unless an exception is recorded in `DECISIONS.md` before extending.

## Failure recovery

| Condition | Action |
|---|---|
| Worker artifact incomplete | Reviewer `FAIL`; return requested fixes; increment attempt |
| Reviewer `FAIL` after two corrections | Mark task `FAIL` or `BLOCKED`; do not start dependent tasks |
| Missing approval | Mark `BLOCKED`; continue unrelated authorized work |
| Native spawn unavailable | Manual fresh-session packet; disclose the limitation |
| Interrupted session | Resume from `STATE.yaml` and artifacts |
| Next prompt absent | Leave that phase `NOT_STARTED`; stop |

## Dry-run evidence

A1 synthetic checks are stored under [dry-run/](dry-run/). They are workflow fixtures, not SEO research.
