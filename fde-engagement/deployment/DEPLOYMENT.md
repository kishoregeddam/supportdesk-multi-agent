# Deployment model and rollout

## Recommended model: customer-controlled AWS VPC
Choose private VPC deployment for the pilot because invoices and contracts contain confidential supplier and financial information, and ERP connectivity is internal. Use private subnets, VPC endpoints/PrivateLink where supported, controlled egress and customer-owned KMS keys. Do not assume every managed service is available in every region; confirm service/model regional availability, residency and contractual requirements before selection.

## Environments
- Dev: synthetic data only, isolated account, no production ERP credentials.
- Test: masked or specifically approved test documents and ERP sandbox.
- Staging: production-like IAM/network/configuration; release candidate validation.
- Production pilot: bounded business unit and supplier allow-list; feature flags and kill switch.

## Release path
1. Infrastructure as code, peer review and security scanning.
2. Deploy to dev; run unit, integration and golden-set regression.
3. Promote immutable artifact to test/staging; validate IAM, data flows, ERP sandbox and disaster recovery.
4. Run shadow mode: recommendations visible to a small reviewer group, no system writes.
5. Enable assisted pilot only after formal exit criteria and control-owner sign-off.
6. Expand supplier cohort gradually using feature flags and weekly quality/adoption gates.

## Resilience
Use SQS with bounded retries and DLQ; idempotency key based on document hash + source system ID; persist workflow state; apply timeouts/circuit breakers to OCR/model/ERP calls. Provide manual AP fallback when dependencies fail. Backups and restore tests cover workflow metadata and audit evidence; source documents remain under approved records policy.
