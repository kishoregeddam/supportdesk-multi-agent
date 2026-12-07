# Incident response runbook — SupportDesk AgentCore

Purpose: detect, contain, investigate and safely roll back a misbehaving agent or tool integration. The on-call incident commander owns severity, communications and recovery decisions.

## 1. Detection and alert triggers

Monitor AgentCore Runtime/Gateway traces, CloudWatch metrics and logs, Cedar policy decisions, CloudTrail, Lambda metrics and the application audit ledger. Alert on:

- Any confirmed cross-tenant or unauthorized record access, PII/secret disclosure, or unapproved side effect (page Security immediately).
- Unexpected tool/action combinations, sudden increases in policy DENY/ALLOW anomalies, repeated policy bypass attempts, or Gateway authorization failures.
- Prompt-injection/guardrail blocks above baseline, repeated unsafe output reports, hallucinated policy answers or unexpected agent handoffs.
- Invocation error rate, p95 latency, throttles, Lambda errors/timeouts, model invocation failures, memory failures or circuit-breaker activations.
- Per-request token/cost ceiling breaches, unusual invocation volume or AWS Budget/anomaly alerts.

Do not put raw prompts, tokens, employee records or customer data in alert payloads. Include request/trace IDs, deployment version and pseudonymous actor/tenant references.

## 2. Triage and severity

- SEV-1: confirmed data exposure, cross-tenant access, unauthorized mutation, credential compromise or broad policy bypass. Immediately page Security, incident commander and service owner.
- SEV-2: sustained unsafe answers, repeated authorization failures, significant service outage or cost runaway without confirmed data exposure.
- SEV-3: isolated quality regression, non-sensitive tool error or limited degradation with safe fallback available.

Preserve evidence before changing resources where doing so does not prolong active exposure. Never delay containment for forensic completeness.

## 3. Containment (first actions)

1. Declare incident, record UTC start time, assign incident commander, security lead and scribe; open incident ticket and communication channel.
2. If an action/data boundary is implicated, disable the affected Gateway target or tool route; detach/disable the affected agent integration if needed. For broad risk, stop new Runtime invocations or route ingress to the human support queue.
3. Switch the affected policy engine to the restrictive ENFORCE configuration or add a reviewed Cedar forbid rule for the affected principal/action. If policy state is uncertain, remove permits/deny by default rather than weakening controls.
4. Revoke or constrain the implicated IAM role/session, rotate exposed secrets, invalidate sessions/memory if identity contamination is suspected, and block affected API credentials.
5. Disable memory writes or retrieval for affected actors/tenants if cross-session contamination is suspected. Do not delete evidence required for investigation; apply a legal/security retention hold.
6. Cap or stop invocation traffic if runaway cost or looping is occurring. Keep a human-operated support channel available.

## 4. Investigation

Use request ID and trace ID to correlate:

- AgentCore Runtime invocation and model/tool spans, handoff sequence, model/prompt/tool-schema version and memory access.
- Gateway request metadata, target invocation, caller IAM principal, Cedar policy version and ALLOW/DENY decision.
- Lambda logs/metrics and downstream API/DynamoDB audit records, including exact record keys accessed (store sensitive values only in approved restricted audit systems).
- CloudTrail management/data events, IAM role assumptions, policy/role/config changes and deployment pipeline commit.
- User report, timestamps, affected tenant/actor, scope of data/action, and whether output or tool results left the trust boundary.

Determine initial access vector, affected identities/records, time window, data exfiltration or side effects, persistence, root cause and whether the issue reproduces. Keep evidence access restricted; record hashes and chain of custody for exported artifacts. Do not copy sensitive payloads into chat or tickets.

## 5. Recovery and rollback

1. Identify last known-good immutable release: container/artifact digest, source commit, model ID, prompt bundle, tool schema, Cedar policy set and infrastructure template version.
2. Roll back through the deployment pipeline to the last known-good Runtime artifact and configuration. Revert the policy bundle to the last reviewed version; do not roll back to a permissive policy simply to restore availability.
3. If a model change caused regression, pin the previous evaluated model/profile. If a prompt or tool change caused it, restore the previous versioned prompt/schema/adapter.
4. Keep the affected tool disabled until authorization tests, data isolation tests and targeted red-team regressions pass. For state corruption, restore only validated backups and invalidate unsafe sessions/memory.
5. Reconcile side effects with the system of record. Use approved compensating transactions; never replay non-idempotent writes blindly.
6. Re-enable in staging, then canary with limited traffic and human review. Watch security, quality, latency and cost indicators before full restoration.

## 6. Closure and follow-up

- Confirm containment, impact scope, customer/employee notification obligations and regulatory/legal escalation with the incident response team.
- Publish a timeline, root cause, affected versions, data/action impact, detection gap, containment, recovery and evidence references.
- Create corrective actions with owners and due dates: code/policy fix, missing tests, alerting, access review, prompt/tool hardening or process changes.
- Add the incident scenario to the regression suite. Close only after Security and service owner sign off.

## 7. Operational safeguards

Maintain an independently controlled kill switch, human fallback, tested deployment rollback, least-privilege break-glass access, immutable audit trail, backup/restore test and quarterly incident exercise. The kill switch must not depend on the misbehaving agent.
