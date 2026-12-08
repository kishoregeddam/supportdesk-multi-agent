# Evaluation plan

## Golden dataset
Build a versioned, access-controlled dataset from representative historical invoices and paired authoritative PO/contract records. Include:
- clean digital PDFs, scans, multi-page invoices and line-item tables;
- supplier name/address variations, invoice number/date formats and currencies;
- tax, freight, discounts, credit notes, partial deliveries and amendments;
- duplicate/replayed invoices, missing PO, split POs and over/under-billing;
- low-quality scans, handwritten marks, multilingual documents and adversarial embedded instructions.

Each record is independently labeled by two AP reviewers; disagreements are adjudicated by finance policy owner. Preserve document hash, label version, annotator and adjudication reason. Split by supplier/time to reduce leakage between train/tune and holdout.

## Metrics and proposed targets
- Critical-field exact match (supplier ID, invoice number, PO, total, currency): ≥98% on eligible documents.
- Critical mismatch precision ≥95%; seeded critical mismatch recall ≥98%.
- Evidence pointer coverage 100% for populated critical fields.
- Abstention rate reported by document type; no reward for guessing.
- Reviewer correction rate, exception routing precision, median touch time and p90 end-to-end latency.
- Slice all metrics by supplier, scan quality, document type, currency and exception class.

## Test strategy
1. Unit tests for schema parsing, arithmetic, duplicate keys and tolerance engine.
2. Golden-set regression on every prompt, model, OCR, policy or connector change.
3. Integration tests against ERP sandbox snapshots and queue retry/DLQ.
4. Security tests for prompt injection, cross-tenant access and authorization bypass.
5. Human acceptance tests with real reviewer workflows.
6. Shadow-mode comparison with existing manual disposition before assisted pilot.

## Drift detection
Monitor input format/OCR quality, field confidence distributions, supplier mix, exception categories, correction rate and quality metrics from sampled reviewer labels. Alert on statistically significant change or thresholds; freeze rollout and re-baseline when drift is material. Re-evaluate before model or policy changes.

## Release gate
No release if critical recall/precision thresholds fail, evidence coverage falls below 100%, schema validation errors rise above approved threshold, or any critical security/control test fails. Store model ID, prompt hash, OCR version, policy version and dataset version with every evaluation run.
