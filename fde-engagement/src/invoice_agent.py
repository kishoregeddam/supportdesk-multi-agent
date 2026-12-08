"""Minimal evidence-grounded invoice extraction and deterministic match example.

This sample is deliberately rule-based to be runnable offline. In a production
implementation, replace extract_fields() with a constrained OCR/LLM adapter,
but retain schema validation, evidence pointers, abstention and human review.
"""
import argparse, json, re
from decimal import Decimal, InvalidOperation
from pathlib import Path

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def extract_fields(invoice):
    text = invoice["text"]
    patterns = {
        "invoice_number": r"Invoice\s*(?:No\.?|Number)?\s*[:#]?\s*([A-Z0-9-]+)",
        "po_number": r"PO\s*(?:No\.?|Number)?\s*[:#]?\s*([A-Z0-9-]+)",
        "invoice_date": r"Invoice\s*Date\s*[:#]?\s*([0-9]{4}-[0-9]{2}-[0-9]{2})",
        "currency": r"Currency\s*[:#]?\s*(USD|EUR|GBP|INR)",
        "total": r"Total\s*[:#]?\s*([0-9]+(?:\.[0-9]{2})?)",
    }
    fields = {}
    for name, pattern in patterns.items():
        match = re.search(pattern, text, re.I)
        if match:
            value = match.group(1)
            start, end = match.span(1)
            fields[name] = {"value": value, "confidence": 0.99,
                            "evidence": {"document_id": invoice["document_id"],
                                         "page": 1, "char_start": start,
                                         "char_end": end,
                                         "quote": text[start:end]}}
        else:
            fields[name] = {"value": None, "confidence": 0.0, "evidence": None}
    return fields

def money(value):
    try: return Decimal(str(value)).quantize(Decimal("0.01"))
    except (InvalidOperation, TypeError): return None

def reconcile(fields, po, contract, tolerance=Decimal("0.01")):
    findings = []
    extracted = {k: (v or {}).get("value") for k,v in fields.items()}
    if not extracted["invoice_number"]:
        findings.append({"code":"MISSING_INVOICE_NUMBER","severity":"high"})
    if not extracted["po_number"]:
        findings.append({"code":"MISSING_PO_NUMBER","severity":"high"})
    if extracted["po_number"] != po["po_number"]:
        findings.append({"code":"PO_REFERENCE_MISMATCH","severity":"high",
                         "invoice":extracted["po_number"],"po":po["po_number"]})
    if extracted["currency"] != po["currency"]:
        findings.append({"code":"CURRENCY_MISMATCH","severity":"high",
                         "invoice":extracted["currency"],"po":po["currency"]})
    inv_total, po_total, contract_total = money(extracted["total"]), money(po["total"]), money(contract["approved_total"])
    if inv_total is None:
        findings.append({"code":"TOTAL_MISSING_OR_INVALID","severity":"high"})
    elif po_total is not None and abs(inv_total-po_total)>tolerance:
        findings.append({"code":"PO_TOTAL_MISMATCH","severity":"high",
                         "invoice":str(inv_total),"po":str(po_total)})
    if inv_total is not None and contract_total is not None and inv_total-contract_total>tolerance:
        findings.append({"code":"CONTRACT_CAP_EXCEEDED","severity":"high",
                         "invoice":str(inv_total),"contract_cap":str(contract_total)})
    missing_evidence=[k for k,v in fields.items() if v["value"] is not None and not v["evidence"]]
    if missing_evidence:
        findings.append({"code":"EVIDENCE_MISSING","severity":"high","fields":missing_evidence})
    return {"decision":"REVIEW_REQUIRED" if findings else "MATCH_CANDIDATE",
            "findings":findings,"policy_version":"pilot-policy-0.1",
            "note":"MATCH_CANDIDATE is not approval or authorization to post/pay."}

def run(invoice, po, contract):
    fields=extract_fields(invoice)
    # Missing critical fields are explicit abstentions, never silently imputed.
    abstain=[k for k in ("invoice_number","po_number","currency","total") if not fields[k]["value"]]
    result=reconcile(fields,po,contract)
    if abstain:
        result["decision"]="REVIEW_REQUIRED"
        result["abstentions"]=abstain
    return {"document_id":invoice["document_id"],"extraction":fields,"reconciliation":result}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--invoice",required=True); p.add_argument("--po",required=True); p.add_argument("--contract",required=True)
    a=p.parse_args()
    print(json.dumps(run(load(a.invoice),load(a.po),load(a.contract)),indent=2))
if __name__=="__main__": main()
