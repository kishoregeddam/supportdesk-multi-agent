# SupportDesk Multi-Agent AI

A production-oriented customer-support multi-agent platform with a supervisor, three specialist agents, typed tools, session memory, approval-gated refunds, evaluation, observability and Docker deployment.

## Projects
- [Production multi-agent capstone](./agents/README.md)
- [AWS Bedrock AgentCore deployment](./aws-bedrock-agentcore/README.md)

## Repository map
| Path | Purpose |
|---|---|
| agents/ | Supervisor and order, shipment, refund specialists |
| tools/ | Typed tool facade and synthetic backend |
| memory/ | SQLite session memory |
| security/ | Authorization, validation, audit and threat model |
| eval/ | 24-case benchmark and metrics runner |
| ops/ | Structured logs and deployment runbook |
| diagrams/ | Architecture and workflow diagrams |
| tests/ | Automated tests |

See [quick start](./agents/README.md). Demo data is synthetic; configure real identity, storage, secrets, monitoring and payment controls before production use.
