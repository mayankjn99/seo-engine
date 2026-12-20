# Task packet A1-DRY-RESUME

```yaml
task_id: A1-DRY-RESUME
phase_id: A1
goal_ids: [E12]
role: orchestrator-resume-probe
attempt: 1
objective: Resume workflow understanding from persistent state and artifacts only.
acceptance_criteria:
  - Report current_phase, A1 status, A2 status, and A2 prompt_supplied from STATE.yaml
  - Confirm dry-run artifacts that exist on disk
  - Do not start A2 or any SEO work
  - Write docs/workflow/dry-run/A1-DRY-RESUME.result.yaml
approved_inputs:
  - docs/workflow/STATE.yaml
  - docs/workflow/prompts/A1.md
  - docs/workflow/dry-run/
  - AGENTS.md
out_of_scope:
  - Load prior chat history
  - Read the whole repository
  - Start A2
  - Edit STATE.yaml
writable_paths:
  - docs/workflow/dry-run/A1-DRY-RESUME.result.yaml
research_boundary:
  budget: named files only
stop_conditions:
  - Resume report written
```
