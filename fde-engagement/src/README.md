# Runnable core agent pattern

`invoice_agent.py` demonstrates a bounded document-processing agent pattern:
1. Extract typed invoice fields from a supplied text representation.
2. Attach evidence offsets and confidence per field.
3. Abstain on missing critical fields.
4. Compare values with authoritative PO and contract fixtures using Decimal arithmetic.
5. Return reason-coded match candidate or human-review decision.

Run from this folder's parent:
```bash
python -m src.invoice_agent --invoice fixtures/invoice_001.json --po fixtures/po_001.json --contract fixtures/contract_001.json
```

This is a deterministic, standard-library demonstration, not OCR or an LLM implementation. In production, add OCR/LLM behind an adapter, preserve strict output schema and evidence lineage, and re-run the golden evaluation suite. The sample does not integrate with an ERP and cannot approve, post or pay an invoice.
