# Render deploy plan

Status: configuration prepared. Service creation and deploy are **not** approved yet.

## Target

- One web service: `seo-engine-preview`
- Plan: `free` (0.1 CPU, 512 MB) per [Render compute plans](https://render.com/docs/compute-plans)
- Runtime: Docker, using the measured `Dockerfile`
- Branch: `release/foundation`
- Auto-deploy: off
- Health check: `/healthz`
- Secret: `SEO_ENGINE_API_TOKEN` set in the dashboard, never committed

## Why Docker

R3 measured the Docker image under a 512000000-byte limit: idle 67.54 MiB, peak 72.30 MiB. Native Python remains unused for this preview.

## Cost and limits

- Compute plan `free` is the intended $0 compute target.
- Free web services can sleep, lose local disk, and share monthly quotas. See [Render Free docs](https://render.com/docs/free).
- No database, disk, worker, cron, or paid plan is included.
- Do not add payment details or upgrade the plan.

## Manual dashboard steps after approval

1. Open https://dashboard.render.com/
2. Confirm the workspace and that no paid resources will be created.
3. Create a Blueprint or web service from `https://github.com/mayankjn99/seo-engine` on branch `release/foundation`.
4. Use `render.yaml` if creating a Blueprint.
5. Set `SEO_ENGINE_API_TOKEN` in the dashboard. Do not paste the token into chat or git.
6. Keep auto-deploy off.
7. Deploy manually from the reviewed `origin/release/foundation` tip after owner approval.

## Validation

`render.yaml` validated with 0 errors against https://render.com/schema/render.yaml.json on 2026-12-20. Render CLI is not installed on this machine, so CLI blueprint validation remains unverified. Blueprint fields were taken from the current [Blueprint YAML reference](https://render.com/docs/blueprint-spec).

## Rollback

First deploy: suspend the service if it fails. Do not upgrade plans. Later rollback requires owner approval.
