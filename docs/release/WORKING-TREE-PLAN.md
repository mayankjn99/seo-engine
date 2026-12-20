# Working-tree plan

## Trees

| Tree | Branch | Role |
|---|---|---|
| Original engine checkout | `main` | Phase B / original CLI baseline. Do not implement release packaging here. |
| Release worktree | `release/foundation` | All R1–R7 implementation, tests, and release docs |

Baseline commit: `3822e5bf1987e75bd0e24a8bc17a3a19500388d0`

## Rules

1. Release edits happen only in the release worktree.
2. Do not switch the original checkout off `main`.
3. Do not reset, stash, or clean the original checkout.
4. Do not modify the Gudswap application.
5. Keep CLI output contracts compatible with the baseline unless a reviewed decision records a difference.
6. Evidence logs stay under `artifacts/release/` and remain gitignored.
7. Render deploy and package registry publishing wait for their approval gates.
