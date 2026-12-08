# Scoping: release 1 boundary and SMART metrics

## In scope
- One legal entity/business unit and a bounded, representative supplier cohort.
- Invoice ingestion from an approved test inbox/object-store drop.
- Extraction of invoice number/date, supplier identifier, PO number, line descriptions, quantities, unit prices, subtotal, tax and total.
- Read-only PO and contract retrieval from approved APIs or curated pilot snapshots.
- Deterministic comparisons for supplier identity, PO reference, quantities, prices, totals, duplicate signals and configured tolerances.
- Evidence-linked review queue, exception reason codes, reviewer corrections and approval capture.
- Audit events, evaluation harness, operational dashboard and export of reviewed results.

## Out of scope
- Autonomous ERP posting, payment execution, bank-detail or supplier-master changes.
- Autonomous contract interpretation or legal advice.
- Negotiation, sourcing, purchase-order creation or amendment.
- Global multi-entity / multi-country rollout in release 1.
- Unreviewed straight-through processing.
- Replacing ERP, AP workflow, identity provider or enterprise records management.
- Unbounded agent access to email, ERP or shared drives.

## SMART success metrics (proposed pilot targets)
Targets are hypotheses pending baseline and risk-owner approval. Measure on a held-out, reviewer-adjudicated dataset and live shadow/pilot cohort.

| Type | Metric | Target | Window / owner |
|---|---|---|---|
| Primary | Median active reviewer touch time per invoice | ≥30% lower vs matched baseline | 8-week pilot; AP process owner |
| Guardrail | Critical mismatch precision | ≥95% | Weekly; compliance + ML lead |
| Guardrail | Critical mismatch recall on seeded cases | ≥98% | Each release; QA lead |
| Guardrail | Unauthorized posting/payment caused by system | 0 | Continuous; finance control owner |
| Quality | Required-field exact-match accuracy on eligible documents | ≥98% | Golden set; data/AI lead |
| Quality | Evidence citation coverage for populated critical fields | 100% | Daily; product owner |
| Adoption | Eligible pilot invoices processed through review UI | ≥80% by week 4 | Weekly; AP lead |
| Adoption | Active trained reviewers using workflow weekly | ≥90% | Weekly; change lead |
| Business | Cost per reviewed invoice | ≥15% reduction vs baseline | End of pilot; CFO delegate |
| Reliability | Service availability during agreed business hours | ≥99.5% | Monthly; platform owner |

## SMART construction notes
- Specific: define denominator, eligible document types and critical fields.
- Measurable: versioned golden set, ERP timestamps, UI events and finance cost model.
- Achievable: targets must be recalibrated after baseline and sample-size analysis.
- Relevant: pair savings with error, audit and control metrics.
- Time-bound: baseline before pilot; weekly pilot review; formal decision at week 8.

## Release milestones
1. Week 0–2: discovery, data access, baseline, policy and threat-model approval.
2. Week 3–4: prototype and offline evaluation.
3. Week 5–6: integration, security validation and reviewer UAT.
4. Week 7–8: shadow mode, then bounded human-approved pilot if exit criteria pass.
