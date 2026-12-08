# Threat model

Assets: customer/order data, session memory, refund requests, approval authority, credentials and audit records.

| Threat | Control |
|---|---|
| Prompt injection | Tool permissions enforced in code; model text cannot grant scopes |
| Cross-customer lookup | Each order/shipment tool checks customer ownership |
| Unauthorized refund | Request/approval split with separate approval scope |
| Malformed tool args | Pydantic schemas and input validation |
| Session mix-up | Memory partitioned by session AND customer |
| PII in logs | Audit metadata only; redaction helper for user-derived text |
| Duplicate approval | State transition rejects already processed requests |
| Secret leakage | Environment injection; never commit .env |
| DoS | Add gateway quotas, rate limits, timeouts and concurrency controls |

Production requirements: verified OIDC/JWT, tenant-aware RBAC, encrypted managed storage, durable workflow/outbox, idempotency keys, approval expiry and dual control, centralized audit retention, dependency scanning and penetration tests. This demo uses synthetic data, local SQLite and a simulated approval; it is not a payment system.

Security invariants: user text is never identity; specialist tools are least privilege; reads enforce ownership; refund execution is never performed by the refund agent; audit records omit raw prompts and secrets.
