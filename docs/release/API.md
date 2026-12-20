# Fixture API contract

Alpha preview. Synthetic fixture operations only.

## Auth

Set `SEO_ENGINE_API_TOKEN` before start. The process refuses to start without it. Send:

```http
Authorization: Bearer <token>
```

The token value is never logged.

## Endpoints

| Method | Path | Auth | Behavior |
|---|---|---|---|
| GET | `/healthz` | no | Constant-time `{"status":"ok"}` |
| GET | `/v1/capabilities` | yes | Honest fixture-only capability flags |
| POST | `/v1/fixture-audit` | yes | Runs the packaged own-site fixture audit |

`POST /v1/fixture-audit` accepts an empty body or `{"mode":"fixture"}`. Extra fields, live modes, URLs, paths, and commands are rejected.

## Limits

- Request body: 256 KiB, enforced while streaming
- Response body: 1 MiB
- One fixture audit at a time; additional requests receive 429
- Temporary files are deleted after each request
- Interactive docs are disabled
- Fixture work runs off the event loop so `/healthz` stays independent
- Audit deadline: 30 seconds; the slot stays held until work finishes
- `SEO_ENGINE_AUDIT_DELAY_MS` is an optional server-side test delay, default 0, max 5000

## Sample calls

```bash
export SEO_ENGINE_API_TOKEN='replace-me'
seo-engine-server
curl -s http://127.0.0.1:8000/healthz
curl -s -H "Authorization: Bearer replace-me" http://127.0.0.1:8000/v1/capabilities
curl -s -H "Authorization: Bearer replace-me" -H "Content-Type: application/json" \
  -d '{"mode":"fixture"}' http://127.0.0.1:8000/v1/fixture-audit
```
