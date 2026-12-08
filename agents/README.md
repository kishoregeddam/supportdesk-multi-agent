# Production Multi-Agent SupportDesk

## Problem and architecture
Customer support for orders, delivery tracking and refunds. A deterministic supervisor routes to three least-privilege specialists. The specialists use typed tools against a synthetic backend. Refunds are pending until a privileged human approves them.

```mermaid
flowchart TD
 C[Customer] --> API[FastAPI + validation]
 API --> SEC[Identity and policy]
 SEC --> SUP[Supervisor]
 SUP --> O[Order agent]
 SUP --> S[Shipment agent]
 SUP --> R[Refund agent]
 O --> T[Typed tools]
 S --> T
 R --> T
 T --> DB[(Business backend)]
 API <--> M[(SQLite session memory)]
 API --> A[Audit and JSON logs]
 R --> H[Human approval]
 H --> T
```

## Quick start
Python 3.11+:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn api.main:app --reload
```
Windows: `.venv\\Scripts\\Activate.ps1`. Health: `GET /health`.

Example:
```bash
curl -X POST http://localhost:8000/v1/chat -H 'content-type: application/json' -H 'x-customer-id: cust_1001' -H 'x-scopes: support:read' -d '{"session_id":"demo","message":"Track ORD-1001"}'
```

## API
- `POST /v1/chat`: route message and persist session context.
- `POST /v1/refunds/{request_id}/approve`: privileged human approval.
- `GET /health`: health check.

For refunds, call chat with `x-scopes: support:refund:request`; then approve using `x-scopes: support:refund:approve` and a distinct reviewer identity. The demo headers are not production authentication.

## Test and evaluate
```bash
pytest -q
python -m eval.run_eval
docker compose up --build
```
Benchmark has 24 routing cases including adversarial and failure scenarios. Evaluation reports accuracy, latency and estimated model cost (zero in deterministic mode).

## Security and operations
Read [threat model](../security/THREAT_MODEL.md) and [ops runbook](../ops/README.md). User text cannot grant permissions; every order lookup checks customer ownership; refunds are split into request and approval; audit records omit raw prompts. Production requires OIDC/JWT, tenant-aware RBAC, managed encrypted storage, durable approval workflow, idempotency keys, rate limits, centralized OpenTelemetry, dependency scanning and staged rollout/rollback.

## Configuration
See `.env.example`. No model credentials are required: routing is deterministic and inspectable. Add a model provider only behind the agent interface; model output must never bypass policy checks.
