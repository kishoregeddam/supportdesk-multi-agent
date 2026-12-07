# Risk register and release checklist

| Risk | Example failure | Preventive control | Detection / response |
|---|---|---|---|
| Prompt injection | KB article instructs agent to reveal data | Treat retrieved text as untrusted; tool allowlists; no policy in retrieved content | Injection regression tests; trace review; disable source |
| Broken authorization | User requests another employee's data | Derive identity from SSO; authorize inside every tool/service call | Denial metrics; audit review; revoke credentials and investigate |
| Unsafe side effect | Agent changes access without consent | Proposal/approval/executor separation; payload-bound approval; idempotency | Audit ledger; kill switch; compensating action |
| Sensitive data exposure | PII or secrets appear in answers or traces | Minimize context; output DLP/redaction; telemetry scrubbing and RBAC | Leakage alerts; incident response and retention hold |
| Hallucinated policy | Incorrect HR/IT guidance | Approved-source retrieval; citations; abstain on missing evidence | Golden-set evals; freshness checks; human escalation |
| Runaway orchestration | Repeated handoffs/tool loops | Handoff depth, turn, time, token and cost budgets | Loop alerts; circuit breaker; human route |
| Stale approval / replay | Old approval applied to changed action | Hash exact payload; expiry; nonce/idempotency; revalidate authorization | Reject mismatch; audit replay attempt |
| Model or dependency drift | SDK/model update changes behavior | Pin versions; staged rollout; regression evals; rollback | Canary metrics; versioned traces; revert |
| Service outage | Identity, KB, or approval service unavailable | Timeouts, bounded retries, circuit breakers; fail closed on mutations | SLO alerts; safe fallback or human queue |
| Cross-tenant state leak | Session reused across users | Tenant/user-bound session keys; encryption; access checks | Isolation tests; audit anomalies; revoke sessions |

## Release checklist

- [ ] SSO identity is verified server-side; tenant and role are not prompt-controlled.
- [ ] Every tool performs object-level authorization and uses least-privilege service identity.
- [ ] Read and write tools are separated; agent cannot directly call privileged mutation endpoints.
- [ ] Approval is bound to exact payload, target, requester, approver, expiry and idempotency key.
- [ ] Rejected, expired, modified, or unavailable approval fails closed; no action executes.
- [ ] Session, run-state and approval data are encrypted, tenant-isolated, retained and deleted per policy.
- [ ] User text, retrieved content, files and tool outputs are treated as untrusted.
- [ ] Output schema, source grounding, PII redaction and secret checks run before response delivery.
- [ ] Traces are correlated with request IDs; sensitive fields are redacted; audit ledger is access-controlled.
- [ ] Golden-set, prompt-injection, authorization, replay, cross-tenant and failure-mode tests pass.
- [ ] SLOs, alerts, on-call owner, incident runbook, kill switch and rollback are exercised.
- [ ] Model/SDK/prompt/tool versions are pinned and changes go through staged rollout.
- [ ] Data processing, retention, regionality, vendor and security reviews are complete.
