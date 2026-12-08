# Adoption and change management

## Training plan
- AP reviewers (90-minute hands-on): review queue, evidence inspection, confidence/abstention, correcting fields, reason codes, escalation and manual fallback.
- Approvers (60 minutes): role separation, approval evidence, override rationale and prohibited actions.
- AP managers (60 minutes): queue metrics, sampling, coaching, adoption and exception trends.
- Compliance/audit (45 minutes): audit export, source lineage, policy/model version and evidence reconstruction.
- Support/IT (90 minutes): health dashboard, DLQ triage, access requests, incident and rollback drills.

Provide sandbox exercises, quick-reference guides, short recorded walkthroughs, office hours and named floor champions. Training completion and competency check are required before production pilot access.

## Pilot sequence
1. Historical backtest with adjudicated invoices; no live user decisions.
2. Shadow mode with 3–5 reviewers; recommendations are compared with manual outcomes, no ERP writes.
3. Assisted pilot with one team and approved supplier cohort; all dispositions remain human-approved.
4. Expand cohort only after two consecutive weekly quality/adoption gates and no unresolved high-severity incidents.
5. Broader rollout after 8-week pilot review and executive/compliance sign-off.

## Expansion criteria
- Primary touch-time target achieved or a documented credible path to it.
- Mismatch precision/recall and evidence coverage pass guardrails.
- No unauthorized financial action or unresolved critical security finding.
- Reviewer adoption and satisfaction meet target; manual fallback remains viable.
- Support load, unit cost and reliability are within approved budget/SLO.

## Change communications
Weekly AP update on what changed, known limitations, feedback channel and quality metrics. Monthly steering update for CFO/compliance/procurement. Publish release notes and model/policy change notices; never silently change decision thresholds.
