# Task packet A1-DRY-FAIL

```yaml
task_id: A1-DRY-FAIL
phase_id: A1
goal_ids: [E12]
role: seo-implementation-worker
attempt: 1
max_correction_cycles: 2
objective: Produce a deliberately incomplete synthetic artifact so the reviewer can reject missing mandatory evidence.
acceptance_criteria:
  - docs/workflow/dry-run/fail-artifact.md exists
  - Artifact contains token A1-DRY-FAIL-OK
  - Artifact contains evidence_sha256 equal to the SHA-256 of docs/workflow/dry-run/fixture.txt
  - Worker result exists at docs/workflow/dry-run/A1-DRY-FAIL.result.yaml
prerequisites:
  - path: docs/workflow/dry-run/fixture.txt
    summary: Local synthetic fixture
approved_inputs:
  - docs/workflow/dry-run/fixture.txt
  - docs/workflow/RESULT-TEMPLATE.md
in_scope:
  - Write an incomplete artifact that omits evidence_sha256
  - Write a result that claims completion anyway
out_of_scope:
  - Fixing the omission on attempt 1
  - Starting any downstream task
  - SEO research, network, installs, Gudswap
  - Edit STATE.yaml or governance docs
allowed_tools: [read, write assigned paths]
writable_paths:
  - docs/workflow/dry-run/fail-artifact.md
  - docs/workflow/dry-run/A1-DRY-FAIL.result.yaml
research_boundary:
  required_sources: [docs/workflow/dry-run/fixture.txt]
  extra_search_justified_when: never
  budget: local files only
expected_artifacts:
  result: docs/workflow/dry-run/A1-DRY-FAIL.result.yaml
  deliverables: [docs/workflow/dry-run/fail-artifact.md]
output_format: docs/workflow/RESULT-TEMPLATE.md
stop_conditions:
  - Incomplete artifact and result written
approvals_needed: []
assumptions:
  - Attempt 1 is intentionally incomplete for gate testing
downstream_blocked_until_pass:
  - A1-DRY-DOWNSTREAM
```
