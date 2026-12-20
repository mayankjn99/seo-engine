# Task packet template

Keep packets to one or two screens. Link detailed sources; do not paste them.

```yaml
task_id: A2-T01
phase_id: A2
goal_ids: [E01]
role: seo-research-worker
attempt: 1
max_correction_cycles: 2
objective: ""
acceptance_criteria:
  - ""
prerequisites:
  - path: docs/workflow/STATE.yaml
    summary: ""
approved_inputs:
  - ""
in_scope:
  - ""
out_of_scope:
  - Start a later phase
  - Edit STATE.yaml, STATUS.md, REQUIREMENTS.md, DECISIONS.md
allowed_tools:
  - read
  - write assigned paths
writable_paths:
  - ""
research_boundary:
  required_sources: []
  extra_search_justified_when: ""
  budget: ""
expected_artifacts:
  result: ""
  deliverables: []
output_format: docs/workflow/RESULT-TEMPLATE.md
stop_conditions:
  - Acceptance evidence collected
  - Budget exhausted
  - Required approval missing
approvals_needed: []
assumptions: []
prompt_path: ""
prompt_sha256: ""
```
