# Phase C Render deployment plan

The Render blueprint selects `phase-c/intelligence`, builds the existing Dockerfile, keeps automatic deployment off, uses `/healthz`, and requires an operator-supplied `SEO_ENGINE_API_TOKEN`. Do not put the token in Git. Deployment remains a separate action.

The current HTTP service exposes an authenticated synthetic fixture audit and capabilities. The `analyze` CLI is a local fixture workflow; live analysis and BYOK are unavailable over HTTP. Deploying this image will not enable arbitrary website analysis. Confirm the desired hosted capabilities and complete their implementation and security review before relying on the service for live websites.

Before deployment, build the image, verify its fixture endpoint and bearer authentication, measure cgroup memory under the 512000000-byte limit including subprocesses, check the Render plan's current limits, and review the branch and secrets. After a deployment is separately authorized, inspect health and capabilities, run a bounded fixture smoke test, and retain the previous working image for rollback. Avoid production or Gudswap changes during local testing.

## Local development-preview smoke

A local image build succeeded. Under `--memory 512000000 --cpus 0.1`, `/healthz` returned 200, unauthenticated `/v1/capabilities` returned 401, authenticated capabilities returned 200, and `/v1/fixture-audit` returned 200 with `synthetic: true`. Cgroup `memory.peak` was 90,214,400 bytes and `memory.events` reported zero OOM events during this single smoke run. This is not the full multi-request release benchmark. Startup under the CPU limit can take longer than an immediate probe.
