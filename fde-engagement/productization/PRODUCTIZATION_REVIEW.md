# Productization review: reusable assets, opportunities and roadmap

## Reusable components
- Document intake, hashing, malware quarantine and event-driven workflow.
- OCR/layout abstraction and evidence-pointer schema.
- Typed extraction contract with confidence and abstention.
- Deterministic matching engine and configurable tolerance policy interface.
- Human review queue, correction capture and approval/audit events.
- Golden dataset tooling, slice-based regression and drift monitoring.
- Tenant isolation, IAM templates, observability, DLQ and incident playbooks.

## Product opportunities
- Configurable invoice-to-PO/contract reconciliation workbench.
- Supplier-specific extraction adaptation with governed onboarding.
- Reusable finance document intelligence APIs and workflow SDK.
- Exception analytics and root-cause insights for procurement.
- Policy simulation to estimate tolerance changes before activation.
- Audit evidence export package for internal/external audit.

## Platform gaps to close before multi-customer product
- Tenant-aware data plane and key isolation, configurable retention and residency.
- Connector framework with ERP-specific idempotency and reconciliation.
- Policy authoring, approval, versioning and simulation UI.
- Model/OCR provider abstraction, cost controls, routing and fallback.
- Evaluation operations: dataset access governance, reviewer adjudication, drift labels and release gates.
- Product-grade RBAC, SSO/SCIM, audit export, support SLAs, metering and admin console.
- Accessibility, localization, tax/currency/rounding rules and document format coverage.

## Roadmap recommendation
- 0–3 months: stabilize single-customer pilot; harden security, evaluation and ERP connector; publish runbooks and adoption baseline.
- 3–6 months: extract tenant configuration, connector SDK, policy versioning and reusable reviewer UX; pilot a second customer with isolated data plane.
- 6–12 months: multi-tenant control plane only if customer security/residency requirements permit; add self-service onboarding, metering, support model and compliance evidence package.
- 12+ months: expand to adjacent finance workflows (credit notes, expense claims, supplier statements) only after core invoice quality and unit economics are repeatable.

## Long-term value creation
The durable value is not simply an LLM extracting invoice text. It is a trusted workflow that connects evidence, enterprise records, deterministic policy, human judgment and measurable operational outcomes. Productize repeatable primitives; keep customer-specific policy, approvals and integration mapping configurable and governed.

## Productization gates
Do not generalize prematurely. Require two or more deployments with repeatable implementation patterns, independently measured quality, acceptable gross margin, support readiness, security review and customer willingness to pay before funding a multi-tenant platform.
