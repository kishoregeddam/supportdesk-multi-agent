# Operations

## Deploy
`docker compose up --build` serves port 8000. SQLite is in a named volume for local demo only.

## Observability
Application and audit events are newline-delimited JSON on stdout. Collect with the container log driver. Add OpenTelemetry SDK/exporter and trace IDs for production. Do not export prompts, PII or secrets.

## Secrets
Use AWS Secrets Manager or SSM Parameter Store with workload IAM, KMS, rotation and no plaintext dumps. Never commit .env.

## Scale
Run stateless API replicas behind an authenticated gateway; move memory to managed transactional storage; use durable queue/outbox for approvals; add per-tenant rate limits, circuit breakers, timeouts and least-privilege IAM.

## Rollback
Use immutable image tags, staged/canary rollout, backward-compatible migrations and health/error/latency monitoring. Shift traffic back to last known-good image and reconcile pending/approved refund records.

## Incident response
Disable affected tool capability, preserve audit identifiers, revoke/rotate credentials, reconcile refunds, restore last known-good image and complete a post-incident review.
