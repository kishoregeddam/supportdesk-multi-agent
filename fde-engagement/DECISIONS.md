# Engagement decision log

| ID | Decision | Rationale | Status / revisit trigger |
|---|---|---|---|
| D-01 | Start with one business unit and a narrow supplier cohort | Contain risk and learn on bounded variation | Proposed; confirm with CFO and procurement |
| D-02 | Human approval remains mandatory for all pilot invoice dispositions | Financial control and auditability | Non-negotiable for pilot |
| D-03 | Deploy inside customer AWS VPC | Data residency, network and IAM control | Validate cloud landing zone and vendor constraints |
| D-04 | Extract evidence before applying deterministic matching rules | Keep model uncertainty separate from policy decisions | Validate with representative invoices |
| D-05 | Use a golden set with reviewer adjudication | Measurable quality and regression protection | Build before shadow mode |
| D-06 | Treat contract clauses and supplier documents as untrusted input | Prompt injection and document-borne content risk | Security design requirement |
| D-07 | No model-initiated payment, supplier-master change or PO mutation | High-impact actions require existing finance controls | Non-negotiable |
| D-08 | Productize reusable workflow primitives, not customer-specific accounting policy | Maintain configurable platform boundary | Reassess after two pilots |

## Open questions for discovery
1. Which ERP/AP platform and supported integration interfaces are authoritative?
2. What are invoice volumes, supplier concentration, currencies, tax regimes and seasonal peaks?
3. Which tolerances are policy-defined by entity, cost center, commodity and contract?
4. What evidence and retention schedule do internal audit and regulators require?
5. Which documents are scanned, multilingual, handwritten, password-protected or amended?
6. Who can approve exceptions, override matching results and change policy?
