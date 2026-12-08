# Discovery: stakeholder map and synthesized persona notes

> Simulation notice: These are synthesized hypothetical interview notes for the fictional scenario, not actual interviews. Validate with named customer stakeholders before committing scope or targets.

## Stakeholder map

| Persona | Role / influence | Goals and concerns | Engagement |
|---|---|---|---|
| CFO / economic sponsor | Budget owner; very high | Lower cost per invoice, faster close, measurable ROI; wary of uncertain savings | Weekly steering, baseline and benefit review |
| Compliance officer | Control owner; very high veto | Complete audit trail, explainable decisions, retention, segregation of duties | Design sign-off, control walkthrough, UAT veto |
| AP / procurement lead | Process owner; high | Reduce repetitive work, handle exceptions, avoid disrupting ERP workflows | Daily design sessions, workflow mapping |
| AP reviewer | Primary user; medium individually, high collectively | Trust, low false positives, clear evidence, easy override | Co-design, shadow-mode feedback, training |
| ERP / integration architect | Technical gatekeeper; high | Stable interfaces, least privilege, supportability, change windows | Architecture and integration reviews |
| Security / privacy | Risk gatekeeper; high | Data minimization, VPC boundaries, encryption, vendor/model controls | Threat model and pre-production approval |
| Internal audit | Independent assurance; high | Reconstructable decisions, evidence lineage, policy versions | Sampling and control testing |

## Synthesized persona interview notes

### Persona A — CFO (hypothetical)
- Current pain: manual effort and delayed exception resolution make the AP operating cost difficult to forecast.
- Desired outcome: lower touch time and faster processing without weakening payment controls.
- Evidence requested: baseline cost per invoice, hours saved, exception rate, payback model and benefits realization owner.
- Concern: an automation rate that rises by incorrectly clearing mismatches is not success.
- Design implication: pair efficiency KPIs with quality and control guardrails.

### Persona B — Compliance officer (hypothetical)
- Current pain: supporting documents and reviewer rationale may be split across email, ERP attachments and shared drives.
- Desired outcome: each recommendation links to source evidence, extraction confidence, policy version, reviewer and timestamp.
- Evidence requested: immutable event history, role separation, retention controls, access logs and reproducible evaluations.
- Concern: model-generated rationale may sound convincing but not be supported by source records.
- Design implication: evidence-grounded outputs, human approval, policy engine outside the LLM, audit export.

### Persona C — Procurement/AP reviewer (hypothetical)
- Current pain: rekeying invoice details and switching between invoice, PO and contract consumes time.
- Desired outcome: one review queue showing extracted values, source snippets, mismatches and next action.
- Evidence requested: side-by-side field comparison, confidence indicators, correction workflow and fast escalation.
- Concern: noisy alerts and opaque scores will cause workarounds and loss of trust.
- Design implication: prioritize high-value fields, show why a mismatch occurred, support correction and feedback.

## Discovery plan to turn hypotheses into facts
- Interview at least two people per critical operating persona, not only managers.
- Observe end-to-end invoice processing and exception handling; measure active touch time separately from queue wait.
- Sample invoices across suppliers, currencies, formats, PO types and exception categories.
- Reconcile interview claims against ERP/AP event logs and finance reports.
- Obtain compliance/security requirements and approved policy documents before architecture sign-off.
