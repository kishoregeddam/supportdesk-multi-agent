# Operations and observability runbook

## Request lifecycle
1. API gateway authenticates SSO token, resolves tenant and role, assigns `request_id`, applies rate limits and request-size policy.
2. Orchestrator loads the user/tenant-bound session and starts a traced SDK run.
3. Preflight checks classify the request and remove or quarantine disallowed content.
4. Triage emits a validated intent; application code applies routing and authorization.
5. Specialist uses only scoped read tools or creates a typed action proposal.
6. Policy evaluates the proposal. If approval is required, persist resumable run state and pause.
7. Approval service presents exact action details. On approval, revalidate identity, authorization, payload hash and expiry; execute once with an idempotency key.
8. Output validator/redactor checks final response. Persist minimal state and audit outcome; return response.

## Telemetry contract
Emit structured events with `timestamp`, `request_id`, `trace_id`, pseudonymous `tenant_key` and `actor_key`, `session_id`, `agent_name`, `tool_name`, `tool_invocation_id`, `approval_id`, `ticket_id`, `policy_decision`, `duration_ms`, `status`, and version identifiers. Do not log access tokens, secrets, full HR records, or raw sensitive payloads.

## Service indicators
- Availability and p50/p95/p99 end-to-end latency
- Tool timeout/error rate by adapter
- Handoff count and maximum depth per run
- Approval queue age, approve/reject/expire rates
- Human escalation and abstention rates
- Guardrail block rate and false-positive review rate
- Grounded-answer score and task completion rate from offline/online evaluations
- Token usage and cost per resolved request

Set numerical SLOs with service owners after baseline measurement; this design intentionally does not invent targets.

## Failure handling
- Identity or policy service unavailable: reject privileged work; route to human support if safe.
- Knowledge base unavailable: disclose inability to verify policy; do not invent an answer.
- Tool timeout: bounded retry only for idempotent reads; never blindly retry writes.
- Approval service unavailable or expired: leave action unexecuted and queue for human follow-up.
- Model/SDK error or budget exceeded: stop the run, preserve safe state, offer human escalation.
- Suspected data leak or unsafe execution: disable affected tool route, preserve audit evidence, invoke incident response.

## Change management
Version model, SDK, prompts, schemas, retrieval configuration and tool adapters. Run golden-set and adversarial tests on every change; canary before broad rollout; monitor drift; maintain rollback and emergency kill switch. Traces support debugging and evaluation; the append-only business audit ledger remains authoritative for who approved and executed actions.
