# Forward Deployed Engineering Engagement: Supplier Invoice Reconciliation

**Capstone simulation | Customer:** Mid-sized financial services company (fictional)  
**Engagement:** Discovery → scoping → solution design → deployment & operations → adoption → productization

This folder contains a complete, internally consistent FDE engagement simulation for automating supplier invoice review against purchase orders (POs) and contracts. It is a proposed pilot design, not a claim that a real customer was interviewed or that a live financial system was deployed. Persona notes, baseline values, sample records and target metrics are explicitly illustrative assumptions to validate during discovery.

## Deliverables map

| Phase | Artifacts |
|---|---|
| 1. Discovery | [Stakeholders and interview synthesis](discovery/STAKEHOLDERS_AND_INTERVIEWS.md), [current-state workflow](discovery/current_state.mmd), [problem and constraints](discovery/PROBLEM_STATEMENT.md) |
| 2. Scoping | [Release scope and SMART metrics](scoping/SCOPE_AND_METRICS.md), [risk and exit criteria](scoping/RISK_AND_EXIT.md) |
| 3. Solution design | [Architecture](design/ARCHITECTURE.md), [diagram](design/architecture.mmd), [security plan](design/SECURITY.md), [evaluation plan](design/EVALUATION.md), [runnable agent sample](src/) |
| 4. Deployment & operations | [Deployment plan](deployment/DEPLOYMENT.md), [IAM and secrets](deployment/IAM_AND_SECRETS.md), [observability](deployment/OBSERVABILITY.md), [rollback and incident playbook](deployment/INCIDENT_RUNBOOK.md), [ownership](deployment/OWNERSHIP.md) |
| 5. Adoption & change | [Training and rollout](adoption/ADOPTION_PLAN.md), [executive dashboard](adoption/EXECUTIVE_DASHBOARD.md), [stakeholder demo script](adoption/DEMO_SCRIPT.md) |
| 6. Productization | [Reusable platform and roadmap](productization/PRODUCTIZATION_REVIEW.md) |

## Quick start: run the core agent pattern

Requires Python 3.10+ and uses only the standard library.

```bash
cd fde-engagement
python -m src.invoice_agent --invoice fixtures/invoice_001.json --po fixtures/po_001.json --contract fixtures/contract_001.json
python -m unittest discover -s tests -v
```

The sample extracts invoice fields, compares them with PO and contract values, emits field-level evidence and routes exceptions for human review. It does not approve or pay invoices. See [sample limitations](src/README.md).

## Engagement framing and assumptions

- Business objective: reduce manual review effort and exception leakage while preserving finance/compliance control.
- Proposed deployment: customer-controlled AWS VPC, private endpoints and customer-managed encryption keys.
- Pilot: one business unit, a limited supplier cohort, historical backtest followed by shadow mode and then human-approved assisted processing.
- No autonomous payment, contract interpretation without citations, or silent write-back.
- The company, stakeholders and all example records are fictional. Illustrative targets are hypotheses, not measured baselines.

## How to review

Start with discovery and scope, then architecture/security/evaluation, then deployment/adoption/productization. The [decision log](DECISIONS.md) records key design choices and open validation questions.
