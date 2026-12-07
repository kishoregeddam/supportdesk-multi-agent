# Architecture decision records

## ADR-001: Application-owned Agents SDK runtime
**Decision:** Use the OpenAI Agents SDK for multi-step execution and handoffs; keep deployment, storage, authorization, approval and business transactions in the enterprise application.

**Rationale:** The SDK is appropriate when the application owns tool implementations, state storage and approval decisions. It supplies the agent loop, handoffs, guardrails, sessions and tracing. Use the Responses API directly for bounded subflows when explicit loop/state ownership is preferable.

## ADR-002: Handoff for domain ownership; agents-as-tools for synthesis
**Decision:** Use handoffs for a domain specialist that should take over the conversation. Use specialist-as-tool for bounded analysis where the coordinator must retain final response ownership.

**Rationale:** This makes responsibility explicit and avoids unnecessary agent proliferation. Route decisions are validated by application code, not accepted as arbitrary free text.

## ADR-003: Mutations require proposal, approval and separate execution
**Decision:** Agents never directly execute privileged mutations. They may prepare a typed proposal; deterministic policy and a human reviewer authorize a separate executor.

**Rationale:** Model output is not authorization. Approval binds to exact arguments and expires; the executor rechecks identity and policy immediately before the side effect.

## ADR-004: Durable state and audit are application-owned
**Decision:** Persist SDK session/run state and approval interruptions in encrypted, tenant-scoped storage. Maintain a separate append-only audit ledger for business actions.

**Rationale:** Conversation continuity, delayed approvals, retention, deletion and compliance require durable application control. Traces are observability, not the system of record for approvals.
