# Production Multi-Agent SupportDesk

## Problem and architecture
Customer support for orders, delivery tracking and refunds. A supervisor routes to three least-privilege specialists. Routing uses AWS Bedrock Converse when `BEDROCK_MODEL_ID` is configured, with an allow-listed JSON label and deterministic fallback. Specialists use typed tools against a synthetic backend. Refunds remain pending until a privileged human approves them.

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
 SUP -. optional .-> B[Bedrock Converse classifier]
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

For refunds, request with `x-scopes: support:refund:request`; approve using `x-scopes: support:refund:approve` and a distinct reviewer identity. Demo headers are not production authentication.

## Test and evaluate
```bash
pytest -q
python -m eval.run_eval
docker compose up --build
```
The 24-case benchmark reports routing accuracy, latency and deterministic-mode estimated cost. Enable Bedrock by setting `BEDROCK_MODEL_ID` to a model enabled in your AWS account and configuring standard AWS credentials/region. Grant only `bedrock:InvokeModel` to the workload role. Model output is parsed and allow-listed; it cannot invoke tools or grant permissions.

## Security and operations
Read [threat model](../security/THREAT_MODEL.md) and [ops runbook](../ops/README.md). User text cannot grant permissions; each lookup checks customer ownership; refunds are split into request and approval; audit records omit raw prompts. Production requires OIDC/JWT, tenant-aware RBAC, managed encrypted storage, durable approval workflow, idempotency keys, rate limits, centralized OpenTelemetry, dependency scanning and staged rollout/rollback.
