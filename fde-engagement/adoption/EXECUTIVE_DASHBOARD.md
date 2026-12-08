# Executive dashboard specification

## One-page steering view

| KPI | Definition | Target | Audience / cadence |
|---|---|---|---|
| Reviewer touch-time reduction | Baseline matched minutes less pilot minutes / baseline | ≥30% | CFO, weekly |
| Cost per invoice | Fully loaded AP labor + platform cost / invoices reviewed | ≥15% reduction | CFO, monthly |
| Critical mismatch precision | Correct critical mismatch flags / all critical flags | ≥95% | Compliance, weekly |
| Critical mismatch recall | Detected seeded critical mismatches / all seeded critical mismatches | ≥98% | Compliance, each release |
| Evidence coverage | Critical populated fields with valid source evidence / all critical populated fields | 100% | Compliance, daily |
| Pilot adoption | Eligible invoices routed through review workflow / eligible pilot invoices | ≥80% week 4 | AP lead, weekly |
| Trained active reviewers | Weekly active trained reviewers / assigned pilot reviewers | ≥90% | AP lead, weekly |
| Control breach count | Unauthorized post/payment or access breach | 0 | All executives, immediate |

Targets are proposed and must be ratified after baseline measurement. Display denominators, sample size, trend, confidence intervals where relevant, cohort filters, data freshness and owner. Never combine quality and efficiency into a single opaque score.

## Decision panel
- Continue: all guardrails pass and adoption trajectory is healthy.
- Hold: quality/adoption under target but no critical breach; time-box remediation.
- Stop: any control breach, critical recall failure or material evidence gap.
