# Scoping: risk assessment and exit criteria

## Risk register

| Risk | Likelihood / impact | Mitigation | Owner |
|---|---|---|---|
| Incorrect extraction | Medium / High | Field-level confidence, evidence, abstention, golden set | AI lead |
| False negative mismatch | Medium / Critical | Seeded adversarial cases, high recall threshold, human check | Compliance |
| Prompt injection in invoice/contract | Medium / High | Treat document text as data; no tools in extraction prompt; schema validation | Security |
| Duplicate or replayed invoice | Medium / High | ERP duplicate checks, idempotency key, immutable source hash | AP engineering |
| Data leakage | Low / Critical | VPC, private endpoints, KMS, scoped roles, DLP and access logs | Security |
| Reviewer over-trust | Medium / High | Human decision ownership, evidence display, training and sampling | AP lead |
| ERP/API outage | Medium / Medium | Queue/retry with bounded backoff, dead-letter, manual fallback | Integration owner |
| Policy drift | Medium / High | Versioned tolerances, approval workflow, regression evaluation | Finance control |
| Low adoption | Medium / Medium | Co-design, usability tests, champions and feedback loop | Change lead |
| Vendor/model change | Medium / High | Pin model/version where possible, regression gate and fallback | AI platform |

## Go-live exit criteria
- Data protection, security architecture and IAM approvals complete.
- Legal/compliance approves retention, data processing and audit design.
- Golden set is independently adjudicated and meets approved field accuracy and mismatch precision/recall targets.
- All critical fields have evidence or explicit abstention; no silent defaulting.
- UAT completed by representative reviewers; no open Sev-1/Sev-2 defects.
- Human approval and segregation-of-duties controls tested end-to-end.
- Rollback, manual fallback, alerting and on-call ownership rehearsed.
- ERP writes disabled for pilot or protected by existing workflow and explicit allow-list.
- Training and support materials published; pilot users acknowledge training.

## Pause / rollback triggers
Any unauthorized financial action, confirmed cross-tenant data exposure, critical mismatch recall below threshold, unexplained audit gap, or sustained error/availability breach pauses processing and returns users to the documented manual workflow.
