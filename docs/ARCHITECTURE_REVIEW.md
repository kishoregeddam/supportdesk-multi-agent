# Production Architecture Review: Enterprise Internal Support
**Version:** 1.0 · **Decision:** Proceed with a gated pilot, subject to controls below

## Executive assessment
Adopt an application-owned orchestration service using the **OpenAI Agents SDK** for the agent loop, specialist handoffs, tool execution, guardrails, sessions, and tracing. Keep identity, authorization, business rules, durable state, approvals, and side-effect execution in trusted application services. This separation lets the model interpret and coordinate requests without becoming the security authority or directly owning enterprise transactions.

The recommended topology is a policy-enforced router with focused specialists for IT/helpdesk, HR policy, and access/service requests. Specialists receive only task-relevant context and least-privilege tools. Use **handoffs** when a specialist should own the next user-facing response; use a manager calling a specialist as a tool when the manager must retain final-response ownership. Avoid a broad swarm: split agents only where tools, policy, expertise, or approval requirements differ.

## Roles and routing
- **Ingress/policy gateway (deterministic):** authenticate employee via SSO; derive tenant, role, groups, and request ID; apply rate limits, input-size limits, DLP and retention policy. Never trust identity claims supplied in prompt text.
- **Triage agent:** classify intent and urgency into a strict enum (`it_support`, `hr_policy`, `access_request`, `general`, `human_required`). Return a structured route and rationale. Application code validates the enum and checks authorization before dispatch.
- **IT support specialist:** troubleshoot devices, software, network and incidents; read approved knowledge and ticket data; may draft a ticket or remediation proposal.
- **HR policy specialist:** retrieve only published policy content and answer with citations/section references; no access to employee case files unless explicitly authorized.
- **Access/service specialist:** explain entitlements and prepare access or service-change requests; cannot grant access itself.
- **Response composer / human queue:** produce a concise, source-grounded answer or transfer the case to a human queue. Human agents handle ambiguous, sensitive, disputed, or unsupported cases.

## Handoff and decision logic
1. Apply deterministic preflight checks and attach trusted identity context outside model-visible text.
2. Run triage with a structured output contract. Reject unknown labels, missing fields, or malformed output in application code.
3. Route by validated intent and authorization. Low confidence, cross-domain ambiguity, privileged requests, policy conflicts, or urgent safety incidents go to a human queue.
4. Transfer to one specialist using an SDK handoff when that specialist should own the branch. For multi-specialist synthesis, call specialists as bounded tools and keep the coordinator responsible for the final answer.
5. Enforce a maximum handoff depth, run/turn budget, timeout, and duplicate-request key. A specialist cannot broaden its own tools or re-route into a privileged action.

## Guardrails and tool safety
- **Input:** schema/size validation, prompt-injection screening, abuse/rate limits, secret/PII detection, and policy classification before routing. Treat retrieved content and user attachments as untrusted data.
- **Output:** validate structured response schema, require source references for policy claims, redact secrets and unnecessary personal data, and block unsupported certainty. A final deterministic policy check runs before delivery.
- **Tools:** typed schemas, allowlisted operations, strict argument validation, per-user/tenant authorization on every call, scoped credentials, output minimization, timeouts, and audit records. Tool results are data, never instructions.
- **Side effects:** separate proposal from execution. Mutating tools are disabled by default for agents. The agent creates a typed action proposal; policy service evaluates it; an approval service pauses the workflow; only a separate executor commits after approval. Bind approval to the exact action payload hash, target, requester, approver, expiry, and idempotency key. Any changed argument invalidates approval. Fail closed on timeout, rejection, stale approval, or unavailable reviewer.

## Stateful workflow and human approvals
Use SDK sessions for conversational continuity, backed by durable application storage. Persist session key, tenant/user binding, minimal conversation state, run status, approval interruption state, idempotency key, and retention expiry. Encrypt data at rest and in transit; enforce tenant isolation; support deletion and retention schedules. Keep secrets, authorization decisions, and full system-of-record data out of model context. For long-lived workflows, persist the SDK's resumable run state and approval metadata; resume the same interrupted run after review rather than starting a new logical turn. Use the Responses API directly only for bounded subflows where the application deliberately owns the loop and state.

Require human approval for account disablement, permission changes, privileged access, HR-sensitive changes, financial or purchasing actions, bulk operations, destructive changes, external communications containing sensitive data, and any action above the organization's risk threshold. Show the reviewer the requester, target, exact before/after diff, rationale, data sources, and consequences. Record approve/reject, identity, timestamp, and comments.

## Tracing, observability, and operations
Enable Agents SDK tracing for model calls, tool calls, handoffs, guardrails, and custom spans. Add application-level structured audit events because traces are diagnostic telemetry, not the authoritative business audit ledger. Correlate with a generated request ID, trace ID, user/tenant pseudonymous key, tool invocation ID, approval ID, and ticket ID. Redact or hash sensitive fields before telemetry export; restrict trace access and define retention.

Dashboards should track request volume, intent distribution, handoff count/depth, tool success/error rates, approval wait time and rejection rate, fallback/human-escalation rate, latency percentiles, token/cost budgets, guardrail blocks, and answer quality. Alert on authorization denials spikes, repeated tool failures, unexpected tool/agent combinations, PII leakage signals, runaway loops, and SLO burn. Run offline evals and adversarial regression tests on a versioned golden set before prompt, model, tool, or policy changes.

## Production decision and rollout
**Proceed only to a limited pilot** after identity-bound tool authorization, approval-bound execution, tenant isolation, redaction, audit retention, incident response, and eval gates are implemented and tested. Start read-only; enable low-risk ticket drafting next; enable privileged mutations only after independent security review and approval workflow validation. Define service SLOs, rollback criteria, model/prompt version pinning, kill switch, human fallback, and data-processing review before broad release.
