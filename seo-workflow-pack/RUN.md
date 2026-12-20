# Run the SEO Engine and Gudswap workflow

## Install once

Extract this directory into the root of your seo-engine repository without replacing existing files. The pack is an input bundle, not a replacement for your repository. It contains GOALS.md, the approved A0/A1 instructions, and ALL-PHASE-PROMPTS.md (the A0–A9 and B0–B10 index and phase prompts).

If root GOALS.md exists, compare it with the bundle. Preserve any deliberate user edits, resolve material differences with the user, and use the verified root file as the governing brief. If missing, copy the bundled GOALS.md to the root. Do the analogous comparison for existing root bootstrap/orchestrator instructions. Never overwrite existing AGENTS.md, docs, code or state simply to install this pack.

## Single launch message — in the seo-engine workspace

> Read seo-workflow-pack/RUN.md and follow the Engine Run instructions. I authorize A0–A9 sequentially, including reuse of verified completed phases. Use Cursor's native harness and fresh isolated subagents/sessions for each phase, retain persistent artifacts, run independent quality gates, and stop only on a genuine blocker/approval or completion of A9. Do not start Phase B. Do not build another agent harness.

## Engine Run instructions for the parent orchestrator

1. Confirm you are operating in seo-engine, preserve existing work, inspect root instructions, GOALS.md and existing status. Treat the bundle as authoritative phase input, subject to verified project instructions and explicit user-approved changes.
2. Load the phase index in ALL-PHASE-PROMPTS.md; do not send the entire file to each worker. Retrieve only the exact section for the next phase (and referenced files when needed). Check existing A0/A1 outputs against their gates; skip them only if verified. Resume from the earliest unmet prerequisite rather than rerun successful phases.
3. Use the current installed Cursor-native delegation capability. Prefer a fresh context/session per phase; within a phase use bounded native workers and an independent reviewer if supported. Pass only the phase section, relevant GOALS IDs/sections, task packet and upstream artifacts. A phase worker must stop and return to the orchestrator at its gate. For A0 and A1, their own "stop/wait" instructions apply to the child worker; the parent is explicitly authorized by the launch prompt to continue through A9 once the gate passes.
4. Check actual available functions and native agent capability, not assumptions about installed Cursor versions. A native subagent may have isolated context without being a separate durable top-level chat. If native delegation is not supported, use documented session mechanisms if already available and safe. Otherwise save the next task packet and request a fresh manual session using the resume instruction below; do not misrepresent sequential turns in one conversation as isolated sessions, install a custom runtime, or silently switch to a broad all-in-one session.
5. Keep a sparse ledger of phase IDs, prompt references, status, attempts, artifact paths and review verdicts. Never bulk load all upstream research. Assign writable paths deliberately; serialize conflicting changes. Require evidence and review before advancing dependent phases. Apply the A1 bounded retry and approval policy. A negative result or unavailable API can be a documented limitation only where the phase's gate permits it. No fabricated metrics, tests or improvements.
6. Continue independent authorized work when a blocker permits it. Do not deploy, publish, purchase APIs, create accounts, change VPN settings, send customer data to services, or start network diagnostics without separate authorization. Do not modify Gudswap during A.
7. At A9, return verified tool commands, reproducible results, limitations, package and integration instructions, and the exact B handoff artifact. Stop. Do not claim ranking or lead increases merely because software passes tests.

### Resume after interruption

> Read seo-workflow-pack/RUN.md, current repository instructions, verified GOALS.md, docs/STATUS.md and the workflow ledger. Resume the authorized A0–A9 sequence from the earliest unmet gate, using the exact phase prompt in ALL-PHASE-PROMPTS.md. Do not rerun passed work unless evidence or inputs changed. Do not start B.

A resume in a fresh chat may be necessary if Cursor cannot autonomously open new sessions, the process stops, or usage is exhausted. The ledger and artifacts, not the conversation, are the durable source of status.

## Later: Gudswap Run (separate authorization and workspace)

After A9 passes, make this same pack accessible in the Gudswap workspace (or a multi-root workspace containing both repositories). Keep engine code and research in seo-engine; do not copy all tools into Gudswap or overwrite Gudswap's instructions. Give the agent the explicit Gudswap repo path and the engine repo/API/CLI path from A9. Inspect their existence and capabilities before starting.

> Read seo-workflow-pack/RUN.md and the verified A9 integration handoff. I authorize B0–B10 sequentially in the Gudswap workspace using the SEO engine as an external reusable toolkit. Use fresh isolated phase contexts and the same workflow gates. Preserve existing code and business behavior. Do not modify the engine unless required by an explicitly authorized bug fix. All external publication, account creation, deployment and design-only network monitoring remain manual approval boundaries.

If the A9 gate is not satisfied, B must not start. The pack contains B prompts now so no further download is required, but the engine run does not authorize them.
