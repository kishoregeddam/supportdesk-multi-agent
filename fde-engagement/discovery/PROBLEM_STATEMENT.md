# Discovery: measurable problem statement and constraints

## Problem statement (hypothesis to validate)
A mid-sized financial services company processes supplier invoices by manually locating purchase orders and contracts, rekeying key fields and resolving mismatches across disconnected tools. This creates avoidable reviewer touch time, variable cycle time, inconsistent evidence capture and scaling pressure. The first release should assist reviewers with evidence-backed extraction and deterministic three-way checks, while retaining existing approval and payment controls.

## Baseline measurement plan
No measured customer baseline was supplied in the brief. During discovery, collect at least 6–8 weeks of representative AP data and establish:
- invoices received and processed by week, entity, supplier and document type;
- median and p90 elapsed cycle time, separating queue wait from active touch time;
- reviewer minutes per invoice by straight-through and exception path;
- exception categories, reopen rate, duplicate rate and downstream correction rate;
- fully loaded labor cost, rework cost and late-payment/discount impact;
- audit sample findings and evidence retrieval time.

## Illustrative target hypotheses
For a controlled pilot, test a 30% reduction in active reviewer touch time, at least 95% precision on auto-detected critical mismatches, at least 98% recall on seeded critical mismatches, and 100% human approval before ERP posting/payment. These are proposed acceptance targets, not claims about current performance.

## Constraints and non-negotiables
- Existing ERP/AP system remains system of record.
- No autonomous payment, supplier bank-detail change, supplier-master update or PO/contract amendment.
- Human reviewer approves all pilot dispositions; existing approval matrix remains authoritative.
- Evidence must point to document/page/region or authoritative ERP record and preserve source versions.
- Customer data stays in approved environment and approved geography; no training on customer data without explicit authorization.
- Least-privilege, segregation of duties, encryption, retention and audit requirements apply.
- Handle duplicate invoices, credit notes, multi-page PDFs, amended contracts, tax and currency differences as explicit cases.
- AI output is advisory; missing or low-confidence evidence results in abstention and review.
