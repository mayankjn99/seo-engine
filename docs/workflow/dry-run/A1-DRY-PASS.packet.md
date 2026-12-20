# Task packet A1-DRY-PASS

```yaml
task_id: A1-DRY-PASS
phase_id: A1
goal_ids: [E12]
role: seo-implementation-worker
attempt: 1
max_correction_cycles: 2
objective: Write a tiny synthetic artifact that copies the fixture token and records the fixture SHA-256.
acceptance_criteria:
  - docs/workflow/dry-run/pass-artifact.md exists
  - Artifact contains token A1-DRY-PASS-OK
  - Artifact contains evidence_sha256 equal to the SHA-256 of docs/workflow/dry-run/fixture.txt
  - Worker result exists at docs/workflow/dry-run/A1-DRY-PASS.result.yaml and follows RESULT-TEMPLATE.md
prerequisites:
  - path: docs/workflow/dry-run/fixture.txt
    summary: Local synthetic fixture; no network
approved_inputs:
  - docs/workflow/dry-run/fixture.txt
  - docs/workflow/RESULT-TEMPLATE.md
  - .cursor/agents/seo-implementation-worker.md
in_scope:
  - Read the fixture, compute its SHA-256, write the artifact and result
out_of_scope:
  - SEO research, network calls, installs, Gudswap, later phases
  - Edit STATE.yaml, STATUS.md, REQUIREMENTS.md, DECISIONS.md, GOALS.md
allowed_tools: [read, write assigned paths, local shasum]
writable_paths:
  - docs/workflow/dry-run/pass-artifact.md
  - docs/workflow/dry-run/A1-DRY-PASS.result.yaml
research_boundary:
  required_sources: [docs/workflow/dry-run/fixture.txt]
  extra_search_justified_when: never for this dry run
  budget: local files only; zero web queries
expected_artifacts:
  result: docs/workflow/dry-run/A1-DRY-PASS.result.yaml
  deliverables: [docs/workflow/dry-run/pass-artifact.md]
output_format: docs/workflow/RESULT-TEMPLATE.md
stop_conditions:
  - Artifact and result written
  - Fixture missing
approvals_needed: []
assumptions:
  - This is a synthetic harness check, not SEO work
```
