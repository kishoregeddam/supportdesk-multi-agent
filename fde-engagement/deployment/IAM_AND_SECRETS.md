# IAM and secrets management

## Workload role boundaries
- Intake role: write quarantined S3 object, tag metadata; cannot read ERP.
- OCR role: read assigned object, write OCR output; no review/approval permissions.
- Extraction role: invoke approved model and read OCR text for the assigned job; no arbitrary network or business tools.
- Matcher role: read PO/contract APIs; write reconciliation result; no ERP mutation.
- Review API role: read assigned case and write reviewer disposition/audit event; no payment capability.
- Audit exporter: append-only write to audit destination; restricted read for authorized audit staff only.
- Deployment role: CI OIDC federation, scoped infrastructure changes; no long-lived access keys.

## Human roles
Reviewer, approver, auditor, operator and policy administrator are separate roles mapped from enterprise IdP groups. Existing finance approval matrix and dual-control policy remain authoritative.

## Secrets
Use AWS Secrets Manager or SSM Parameter Store SecureString with KMS, private access, rotation and CloudTrail. Prefer IAM roles and short-lived tokens over static keys. CI uses GitHub OIDC federation with narrowly scoped role trust and environment protection. Secrets never enter source control, container images, prompts, logs or exception payloads.

## Governance
Review IAM policy changes, model access and policy configuration via PR/change approval. Quarterly access recertification, emergency access process, break-glass logging and immediate revocation for leavers are mandatory.
