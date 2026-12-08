# Solution design: architecture and component choices

## Target workflow
1. Receive a document into a quarantined intake bucket; malware scan, hash and assign immutable document ID.
2. OCR/layout processing produces page/region text and coordinates.
3. A constrained extraction agent returns a typed JSON schema with field-level confidence and evidence pointers. It cannot call ERP tools.
4. Validation layer checks schema, arithmetic, required fields and evidence references.
5. Read-only connectors fetch authoritative supplier, PO and contract snapshots.
6. Deterministic policy/matching engine applies versioned tolerance rules; an LLM does not decide accounting policy.
7. Exception service classifies mismatches and abstentions.
8. Reviewer UI presents original document beside extracted values, source evidence, PO/contract values and reason codes.
9. Reviewer corrects/approves/rejects; approval event is captured with identity, timestamp and policy/model versions.
10. Only the existing ERP approval process may post or pay. Pilot has no autonomous payment capability.

## Component list

| Component | Responsibility | Suggested technology |
|---|---|---|
| Intake | Secure upload, malware scan, hashing | S3 + event trigger + AV scanner |
| OCR/layout | Text, tables, page/region coordinates | Textract or approved OCR |
| Extraction agent | Schema-bound field extraction | Bedrock model behind adapter |
| Validation | Schema, arithmetic, evidence and confidence | Python/Pydantic service |
| Records connectors | Read-only supplier/PO/contract snapshots | Private API adapters |
| Match/policy engine | Deterministic tolerances and reason codes | Python service + versioned policy |
| Review queue | Evidence display, correction, disposition | Existing AP UI extension or web app |
| Workflow | Retry, DLQ, approval handoff | SQS + Step Functions |
| Audit/evaluation | Immutable event trail and regression suite | CloudWatch + S3 Object Lock / approved audit store |

## Technology rationale
- Customer AWS VPC and private connectivity reduce data boundary ambiguity and integrate with existing AWS controls.
- Bedrock provides managed foundation-model access without operating model-serving infrastructure; exact model selection requires data residency, legal, quality and cost evaluation.
- OCR/layout service handles scans and tables; extraction model is not treated as a substitute for deterministic numeric validation.
- Step Functions/SQS separate long-running document work from interactive reviewer experience and support retries/DLQ.
- S3 versioning and KMS provide document lineage and encryption; retention/immutability must align with customer records policy.
- Use managed relational storage for job state and policy metadata; do not treat object storage as a transactional queue.

## Architecture diagram
See [architecture.mmd](architecture.mmd). The design is deliberately human-in-the-loop and read-only against finance source systems.
