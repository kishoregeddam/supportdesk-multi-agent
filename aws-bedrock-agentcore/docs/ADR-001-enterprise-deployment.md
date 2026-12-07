# ADR-001 — Enterprise deployment on Amazon Bedrock and AgentCore

- Status: Proposed production target; implementation is a reference scaffold
- Scope: SupportDesk multi-agent service
- Review trigger: Region, model, identity provider, data classification, or tool-permission changes

## Decision

Use Amazon Bedrock for foundation-model inference and Amazon Bedrock AgentCore for managed agent runtime, gateway, memory, policy enforcement and observability. Keep enterprise identity, authorization, data access, approvals and durable business transactions in deterministic services outside the model.

Target request path:
1. Enterprise API ingress validates workforce OIDC/JWT, derives immutable subject, tenant and group claims, applies request limits and emits a correlation ID.
2. AgentCore Runtime hosts a Strands orchestrator and narrowly scoped specialists. The model may select among exposed tools but is never the authorization authority.
3. AgentCore Gateway exposes versioned MCP tools. Use AWS IAM for service-to-service calls; use JWT/OAuth where the gateway must authorize end-user principals directly.
4. AgentCore Policy evaluates Cedar policies at the Gateway boundary in ENFORCE mode after a LOG_ONLY validation period.
5. Lambda adapters validate schemas, derive trusted caller context, enforce tenant/object-level authorization, and access approved enterprise APIs or data stores.
6. AgentCore Memory stores only minimal, tenant/actor/session-scoped conversational context. System-of-record data remains in enterprise systems.
7. CloudWatch logs, AgentCore traces, policy decisions and a separate append-only business audit ledger provide observability and accountability.

## Model and inference region

- Initial model: Claude Sonnet 4, using us.anthropic.claude-sonnet-4-20250514-v1:0 as configured in the reference runtime. Pin the model identifier and evaluate replacements before rollout.
- Initial region: us-west-2, matching repository defaults. The us. inference profile is a US-geography cross-region profile; confirm current model/profile availability and applicable AWS regional processing terms before enabling it.
- Data residency: This is a US-residency example, not a global residency guarantee. Deploy in the approved jurisdiction, use an inference profile whose routing geography satisfies the data-processing agreement, keep data stores/logs/memory in approved regions, and verify backup, support and telemetry processing locations. If the business requires India or another jurisdiction, do not reuse this US profile without legal and security approval; select a supported in-region model/profile and validate dependent AgentCore features.
- Fallback: Fail closed for privileged actions if the approved model/region is unavailable. A fallback model must pass the same evaluation suite and data-residency review; no silent cross-region failover.

## IAM and authorization

- Separate deployment roles, Runtime execution roles, Gateway service roles, Lambda execution roles, CI/CD roles and break-glass operator roles.
- Runtime roles may invoke only the approved Bedrock model/profile, designated Gateway and required Memory resources. Gateway service roles may invoke only registered Lambda targets. Lambda roles receive table/API-specific permissions, not wildcard access.
- Use short-lived role credentials, IAM condition keys where supported, permission boundaries/SCPs, CloudTrail and periodic access review. No long-lived AWS keys in code, environment files or CI logs.
- Cedar policies use explicit principal, action and gateway resource identifiers. Default deny applies; any matching forbid overrides permits. The examples in docs/policies/ are templates and must be schema-validated against the deployed Gateway before enforcement.
- End-user identity must be derived from verified JWT/IAM context, never from a caller-supplied actor_id field. Lambda must enforce tenant and record-level authorization even when Cedar permits the tool invocation.

## VPC and network design

- Place private enterprise data adapters (Lambda where VPC access is required), private data stores and internal APIs in private subnets with no public inbound path. Use security groups with narrowly scoped egress.
- Prefer VPC endpoints/PrivateLink for supported AWS service traffic (for example DynamoDB gateway endpoint, CloudWatch Logs, KMS, Secrets Manager and Bedrock Runtime interface endpoints as required by the selected integration). Route required external dependencies through controlled egress; inspect DNS, endpoint policies and TLS.
- Configure AgentCore Runtime VPC connectivity only where the deployed AgentCore feature and chosen integration support it; verify the current service networking model and endpoint requirements in the target region. Do not assume that putting Lambda in a VPC makes the managed AgentCore control plane or Gateway private.
- Separate application, data and management subnets/security groups. Enable VPC Flow Logs and relevant CloudTrail data events. Use private DNS for interface endpoints and deny broad outbound traffic by default.

## Data protection and residency

- Classify data before indexing or memory storage. Minimize prompt context and tool outputs; redact secrets and unnecessary personal data before model calls and telemetry.
- Encrypt DynamoDB, S3, logs, memory-backed data where configurable, and backups with customer-managed KMS keys where policy requires; restrict key policies and rotate keys. Enforce TLS in transit.
- Define retention and deletion for prompts, traces, memory, logs, backups and evaluation datasets. Keep raw customer/employee records out of traces. Use synthetic or approved de-identified data in development.
- Tenant isolation must be enforced in the adapter/data layer using verified claims. A policy permitting a tool is not proof that a caller may access every record returned by that tool.

## Availability, safety and operations

- Expose read-only tools first. Any future write is a proposal to a separate approval service and idempotent executor; the agent cannot execute privileged writes directly.
- Apply request, token, tool-call, handoff-depth, timeout and concurrency budgets; bounded retries only for idempotent reads; circuit breakers and human fallback.
- Pin model, prompts, tool schemas, dependencies and infrastructure versions. Deploy through dev → staging → canary → production with automated security/evaluation gates and a tested rollback.
- Alert on auth denials, unexpected tool/agent combinations, data-loss signals, policy violations, elevated error/latency, budget burn and SLO exhaustion.

## Cost controls

- Set per-request token and tool-call ceilings, maximum response tokens, handoff depth and wall-clock timeout.
- Use Bedrock model invocation metrics and application-level token/cost attribution by environment and use case. Configure AWS Budgets and anomaly detection with owner-tagged alerts.
- Use smaller approved models for deterministic classification only when evaluation shows equivalent safety/quality; cache only non-sensitive, tenant-safe knowledge; cap concurrency and batch offline evaluations.
- Apply DynamoDB on-demand or provisioned capacity based on measured load, TTL for eligible ephemeral data, bounded Lambda memory/timeouts, log sampling/retention and lifecycle policies.
- Require a cost estimate and budget owner for new tools, memory strategies, retrieval indexes and production traffic increases.

## Consequences and known gaps

The repository is a deployable reference scaffold, not proof of a provisioned or production-certified AWS environment. Its current sample accepts actor_id from the request payload, has a single Runtime role, uses demo DynamoDB tables, and performs a small table scan for knowledge search. Before production: derive identity from verified claims; split roles by specialist/tool privilege; implement tenant/object authorization in each adapter; replace demo search with a managed retrieval service; add policy engine and tests; review VPC, KMS, retention, alarms, SLOs and incident procedures. No AWS resources are asserted to be deployed by this repository.
