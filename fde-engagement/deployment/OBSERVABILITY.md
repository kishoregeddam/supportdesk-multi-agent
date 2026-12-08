# Observability: logs, metrics, traces and alerting

## Structured logs
Emit JSON events with timestamp, request/correlation ID, document ID (opaque), workflow stage, outcome code, service version and latency. Do not log raw invoice text, bank details, tax identifiers, full prompts or credentials. Restrict and retain logs according to compliance policy.

## Metrics
- Intake volume, processing backlog, queue age and DLQ depth.
- OCR/extraction success, schema failure, abstention and per-field confidence distributions.
- Match candidate / exception / duplicate / manual override counts.
- Golden-set and sampled reviewer quality: exact match, mismatch precision/recall, evidence coverage.
- Median/p90 processing latency, dependency errors, throttles and cost per invoice.
- Reviewer touch time, correction rate, weekly active users and manual fallback rate.

## Traces
Propagate correlation IDs across intake, OCR, model call, validation, ERP read, match, review and audit. Capture dependency timings and retry counts, not document content. Sample high-volume success traces and retain all error/security traces under policy.

## Alerts
Page on any unauthorized write/payment attempt, cross-tenant access signal, audit event gap or critical recall regression. Alert on sustained DLQ growth, processing backlog, dependency error rate, availability, cost spike and reviewer correction drift. Thresholds are set with SRE and business owners during staging; do not hardcode unvalidated SLOs.
