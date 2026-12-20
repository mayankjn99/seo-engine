# Result and review contract

Workers write the result. Reviewers return the review block. The orchestrator stores both and is the only writer of `STATE.yaml`.

## Worker result

```yaml
task_id: ""
phase_id: ""
goal_ids: []
role: ""
attempt: 1
status_claimed: IN_PROGRESS  # worker claim only; not a gate
findings:
  - claim: ""
    tag: verified_source_observation  # or vendor_claim, community_anecdote, hypothesis, unavailable
    evidence: ""
artifact_paths: []
source_references:
  - url_or_path: ""
    retrieved: ""
    evidence: ""
changed_files: []
checks:
  - command: ""
    result: ""
    classification: tested  # tested, untested, mocked, post_deployment, n/a
limitations: []
blocked_work: []
proposed_next_action: ""
```

Implementation results must distinguish tested, untested, mocked, and post-deployment outcomes. Research results must tag claim quality.

## Independent review

```yaml
task_id: ""
phase_id: ""
goal_ids: []
reviewer_role: seo-independent-reviewer
verdict: FAIL  # PASS, FAIL, or BLOCKED
rationale: ""
missing_acceptance_criteria: []
requested_fixes: []
evidence_inspected: []
checks_rerun:
  - command: ""
    result: ""
worker_claims_accepted: false
```

A `PASS` verdict requires inspected artifacts and evidence. Worker claims alone are insufficient.
