# Release decisions

## RD001 — Isolate release work on `release/foundation`

- **Status:** accepted
- **Decision:** Initialize Git in the original engine checkout, commit the reviewed A9 tree as baseline `3822e5bf1987e75bd0e24a8bc17a3a19500388d0` on `main`, and perform R1–R7 in a separate worktree on branch `release/foundation`.
- **Rationale:** Phase B may continue against the original engine checkout. Release packaging must not overwrite that tree.
- **Alternatives considered:** editing the main checkout in place; using a second clone.
- **Reconsider when:** Phase B hands off and the owner authorizes a merge.

## RD002 — Exclude generated, copied, and local-only files from the baseline

- **Status:** accepted
- **Decision:** Do not commit `.venv/`, `artifacts/`, `tmp/`, `.cache/`, `handoff/`, `seo-engine-handoff.zip`, `seo-engine.code-workspace`, egg-info, or caches.
- **Rationale:** Those paths are generated, copied handoff material, or local editor state. `docs/integration/` remains the consumer contract.
- **Reconsider when:** a later review finds a required source file was excluded.

## RD003 — Use the owner-created public GitHub repository; do not push in R0

- **Status:** accepted
- **Decision:** `gh` is authenticated as `mayankjn99`. The owner created `https://github.com/mayankjn99/seo-engine` and approved keeping it public. R0 does not add a remote or push. R4 must use the existing repo, preserve the MIT `LICENSE` initial commit, and must not force-push.
- **Rationale:** The repository already exists and is public. RELEASE-GATES forbid overwriting an existing remote history and require explicit approval before push.
- **Reconsider when:** the owner requests a different repository or a visibility change.

## RD004 — Do not modify Gudswap during the release track

- **Status:** accepted
- **Decision:** Observe Gudswap only to avoid collisions. Do not edit, test, or deploy Gudswap production.
- **Rationale:** RUN.md and the user prompt forbid Gudswap production changes.

## RD005 — Deploy the preview as Docker on Render Free

- **Status:** accepted
- **Decision:** Use the measured Docker image, one Free web service, branch `release/foundation`, auto-deploy off, health check `/healthz`, and dashboard-only `SEO_ENGINE_API_TOKEN`.
- **Rationale:** R3 memory evidence was collected from that image under a 512000000-byte limit. Native Python remains unused for this preview.
- **Reconsider when:** the owner rejects Docker, or a later measured native install is preferred.

## RD006 — Stop before Render create/deploy

- **Status:** accepted
- **Decision:** R5 may prepare and validate `render.yaml`. R6 cannot create or deploy a Render service until the owner explicitly approves that action.
- **Rationale:** Production deployment is a distinct approval gate. Silence is not approval.

## RD007 — Do not embed the branch tip SHA in the same commit that records it

- **Status:** accepted
- **Decision:** Release docs name `origin/release/foundation` and the package-build commit `90acb84`. Reviewers observe the live tip and latest CI at review time.
- **Rationale:** Writing the tip SHA into the ledger creates a new tip, so the recorded SHA is immediately stale.
- **Reconsider when:** a remote tag or GitHub release pins an immutable commit.
