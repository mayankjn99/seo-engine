# A1 synthetic dry-run summary

Date: 2026-12-19. Local fixtures only. No SEO research, network calls, installs, or Gudswap edits.

## Native capability used

- Native Task subagents: available (`generalPurpose`)
- Custom `.cursor/agents/` names as Task `subagent_type`: not available in this session. Probe error: `Invalid option: expected one of "generalPurpose"|"explore"|...`
- Fallback used: fresh `generalPurpose` workers/reviewers with the matching role file and packet in the prompt
- Git worktrees: unavailable because the workspace is not a Git repository

This dry-run proves native isolated worker/reviewer sessions. It does not prove automatic routing to custom agent names.

## Checks

| Check | Result | Evidence |
|---|---|---|
| Pass path | `PASS` | Worker wrote `pass-artifact.md` with token and fixture SHA-256 `f3b3dab13329387397afdfa9d153009caa9258056789d7ed9c6d370fe91c2584`. Reviewer inspected files, recomputed the hash, and returned `PASS`. Orchestrator then advanced `A1-DRY-PASS` in `STATE.yaml`. |
| Fail path | `PASS` as a gate test | Attempt 1 artifact omitted `evidence_sha256` while the worker claimed `PASS`. Reviewer returned `FAIL`. `A1-DRY-DOWNSTREAM` stayed `NOT_STARTED`. |
| Targeted correction | `PASS` | Attempt 2 added the missing hash. A fresh reviewer inspected files and returned `PASS`. |
| Resume | `PASS` | Fresh resume probe read `STATE.yaml`, the stored A1 prompt, and dry-run artifacts, then wrote `A1-DRY-RESUME.result.yaml` without starting A2. |
| A2 hold | `PASS` | No A2 prompt was supplied. `docs/workflow/prompts/A2.md` is absent. `STATE.yaml` keeps A2 `NOT_STARTED` with `prompt_supplied: false`. |

## Commands

```text
shasum -a 256 docs/workflow/dry-run/fixture.txt
# f3b3dab13329387397afdfa9d153009caa9258056789d7ed9c6d370fe91c2584  docs/workflow/dry-run/fixture.txt

shasum -a 256 GOALS.md docs/workflow/prompts/A1.md
# 54d7ae5029cfd4e6b09f8383f5e034b7f005eadcc710e6f771198e13b3eb3ff3  GOALS.md
# 5ff5a1b5e6748551c3bdc12c9d6a9313ab460a90a80f146e33b83b9cf174f0f8  docs/workflow/prompts/A1.md
```

## Sessions

- Pass worker: `8f49b879-c688-4457-b2c2-16117606da74`
- Pass reviewer: `2ec2abbc-9e85-427a-84d6-50e725b16ce9`
- Fail worker: `cabf14fd-1666-42da-b467-2202c857dc03`
- Fail reviewer: `1661129b-e5df-48b9-b992-bea7284ecc3e`
- Correction worker: `d08efba1-712b-4173-b9e2-fb7188e1434a`
- Correction reviewer: `b6216d55-e8f3-46a8-9d9f-7debba6a157e`
- Resume probe: `4b402e76-0321-4535-9e5d-c31e9102ed55`
