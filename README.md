# Enterprise Internal Support — Agent Architecture Review

Production-oriented reference design for an enterprise internal support platform using the OpenAI Agents SDK and Responses API.

## Submission artifacts
- **[1–2 page architecture review](docs/ARCHITECTURE_REVIEW.md)**
- [System architecture diagram](docs/architecture.mmd)
- [Risk register and release checklist](docs/RISK_REGISTER.md)
- [Operations and observability runbook](docs/OPERATIONS.md)
- [Architecture decision records](docs/ADRs.md)

## Executive recommendation
Use an application-owned orchestration service built on the **OpenAI Agents SDK**. A deterministic policy layer authenticates the employee, applies authorization and data boundaries, and classifies action risk. A triage agent routes to narrow domain specialists. Read-only capabilities execute under the caller's identity; mutations are proposed as typed actions and require policy checks plus human approval before a separate executor performs them. Persist conversation and approval state outside the model, and correlate every request with SDK traces and application audit events.

This repository is an architecture/design submission, not a deployable service. It contains no production credentials, live integrations, or claims of load/security certification.

## Deployment assumptions
The deploying organization supplies an enterprise identity provider, ticketing/ITSM system, HR/identity directory, knowledge base, and approval service. Integrations must enforce authorization server-side; model instructions are not an access-control boundary.

## References
- [Agents SDK](https://developers.openai.com/api/docs/guides/agents/sdk)
- [Orchestration and handoffs](https://developers.openai.com/api/docs/guides/agents/orchestration)
- [Guardrails and human review](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals)
- [Running agents and state](https://developers.openai.com/api/docs/guides/agents/running-agents)
- [Results and state](https://developers.openai.com/api/docs/guides/agents/results)
- [Integrations and observability](https://developers.openai.com/api/docs/guides/agents/integrations-observability)
- [Responses API tools](https://developers.openai.com/api/docs/guides/tools)

**Status:** Design review v1.0. Validate deployment-specific controls, data residency, retention, identity integration, tool contracts, SLOs, and threat model before production rollout.
