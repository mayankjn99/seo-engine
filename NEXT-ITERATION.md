# Next iteration

## Mandatory before deployment

- **P0, unknown effort — Release validation pending.** Docker build, deployment-sized memory benchmark, and final security and packaging gates have not yet been run. Complete and evaluate these checks before deployment; benefit: establish the actual release safety and resource envelope.

## Post-deployment improvements

- **P2, small — Validate link-level fixture flag types.** The GSC importer conservatively treats truthy non-boolean flags as fixture but does not reject them. Align validation with query-row flags and add malformed-input regression tests; benefit: clearer operator errors.
- **P1, medium — Add a real authorized BYOK provider.** The current BYOK adapter is mock-only; implement and verify bounded tokens, cost, deadlines and disclosure with an approved provider before depending on native API inference. Benefit: autonomous model-backed reports without a coding-agent session.
- **P2, small — Validate inference with a real local-agent session.** The packet/resume example uses a synthetic prewritten result; exercise an actual agent and retain explicit human review. Benefit: evidence of the practical integration.
- **P1, medium — Complete live analysis over the hosted API.** The preview API is fixture-only; implement and validate an explicitly authorized, bounded target workflow before using the service for real websites.
- **P1, medium — Complete C8 report synthesis.** Validated inference claims are displayed with review flags but are not incorporated into action/content synthesis; the candidate article requires fact review. Verify resume with nonempty results and changed inputs.
- **P1, small — Complete Docker release benchmark.** The single local 512 MB smoke passed; 10 sequential requests, overlap, and deployment-platform measurements remain unverified.
