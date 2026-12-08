# Final stakeholder demo script (20 minutes)

## Audience and purpose
CFO, compliance officer, procurement/AP lead, reviewer, ERP architect and security. Demonstrate assisted review and controls, not autonomous payment.

## Run of show
1. (2 min) Re-state baseline problem, pilot scope and non-negotiables.
2. (3 min) Upload sample invoice and show quarantine, document ID and processing status.
3. (4 min) Show extracted invoice number, date, PO and total with source evidence pointers.
4. (4 min) Compare with PO and contract; intentionally introduce a total mismatch and show reason-coded exception.
5. (3 min) Reviewer corrects a field, records rationale and submits for existing approval workflow.
6. (2 min) Show audit record: actor, timestamp, source hash, policy/model versions and evidence.
7. (2 min) Show quality/adoption dashboard, open risks, rollback and manual fallback.

## Talk track by stakeholder
- CFO: quantify touch-time and cost change against measured baseline; state uncertainty and sample size.
- Compliance: show evidence lineage, role separation, human approval and zero payment permissions.
- Procurement: show corrections, clear exception explanations and feedback path.
- Technology/security: show private deployment, IAM boundaries, observability and kill switch.

## Demo safety
Use synthetic fixtures only. Do not connect production payment endpoints. If any step fails, use recorded synthetic output and explain the failure; never imply a live integration that is not deployed.
