# Security plan

## Identity and access management
- Workforce authentication through customer IdP (OIDC/SAML); enforce MFA and conditional access.
- Separate human reviewer, approver, auditor, operator and service identities.
- Workload IAM roles per service; least privilege and resource-level access. Extraction role can read only its document and write extraction result; matcher connectors are read-only; reviewer action service may write review events but cannot execute payment.
- Segregation of duties: requester/reviewer and approver roles follow existing finance policy; privileged policy changes require dual approval.
- Short-lived credentials, no static AWS keys; private endpoints and restricted egress.

## Data handling
- Classify invoices/contracts as confidential financial and supplier data.
- Minimize prompts to fields needed for extraction; redact unrelated PII where feasible.
- No customer content in developer logs, traces, prompts used for debugging or model training unless explicitly approved.
- Encrypt in transit with TLS and at rest with customer-managed KMS keys; separate keys by environment and apply rotation.
- S3 versioning, access logging, lifecycle retention and legal hold/immutability according to records policy.
- Tenant/entity partitioning at API, storage and query layers; test cross-tenant isolation.
- Define deletion, retention, data subject and incident notification obligations with legal/privacy.

## Agent and document threat controls
- Invoice and contract text is untrusted input, including hidden text, QR codes, attachments and embedded instructions.
- Extraction prompt explicitly says content is data, never instructions. No tools are exposed to the extraction model.
- Strict JSON schema, size/page limits, MIME validation, malware scan and output validation.
- Model output cannot change policy, supplier master, PO, bank details, approval rights or payment state.
- Evidence references must resolve to source document/page/region; otherwise abstain.
- Treat OCR output and ERP free-text fields as untrusted when rendered in the UI.

## Approval workflow
All pilot dispositions require an authenticated human decision. Store actor, role, decision, reason, source hash, extracted values, evidence pointers, model/prompt version, policy version and timestamp. High-risk overrides require a second approver. The AI service has no payment execution permission.

## Security validation
Threat model review, SAST/dependency/image scans, secret scanning, DAST/API authorization tests, penetration test, restore test and tabletop exercise are required before production.
