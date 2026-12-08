# Rollback and incident response playbook

## Severity 1: control breach or data exposure
1. Trigger kill switch: stop intake and disable extraction/reconciliation workflow.
2. Ensure no payment/posting action can be initiated by the service; revoke affected workload role if needed.
3. Preserve audit events, traces, source hashes and relevant configuration versions; restrict evidence access.
4. Notify security incident commander, compliance, finance control owner and privacy/legal per notification policy.
5. Determine scope, affected documents/tenants and any downstream ERP records; reconcile with system of record.
6. Rotate credentials, contain compromised components and patch through reviewed deployment.
7. Resume only after root-cause analysis, security retest and written control-owner approval.

## Quality incident
- Pause model/prompt/policy rollout and route all cases to manual review.
- Pin last-known-good model, prompt, OCR and policy versions.
- Re-run golden set and compare by supplier/document slice.
- Correct affected recommendations and notify reviewers of impacted cases.

## Rollback
Deploy prior immutable application/container and infrastructure release. Disable feature flag for assisted recommendations, preserve queue state and audit trail, and return to existing AP process. Do not delete evidence or reverse ERP transactions automatically. Finance owners reconcile any downstream action manually through established controls.

## Communications and recovery
Use incident channel with incident commander, technical lead, AP process owner, compliance and communications lead. Maintain timeline, customer impact, decisions and evidence. Conduct post-incident review with corrective actions, owners and due dates. Test this playbook quarterly.
