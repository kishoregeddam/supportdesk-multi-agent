import unittest
from src.invoice_agent import run
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
def fixture(name): return json.loads((ROOT/"fixtures"/name).read_text())
class InvoiceAgentTests(unittest.TestCase):
    def test_matching_invoice_is_only_candidate(self):
        out=run(fixture("invoice_001.json"),fixture("po_001.json"),fixture("contract_001.json"))
        self.assertEqual(out["reconciliation"]["decision"],"MATCH_CANDIDATE")
        self.assertIsNotNone(out["extraction"]["total"]["evidence"])
    def test_mismatch_routes_to_review(self):
        po=fixture("po_001.json"); po["total"]="900.00"
        out=run(fixture("invoice_001.json"),po,fixture("contract_001.json"))
        self.assertEqual(out["reconciliation"]["decision"],"REVIEW_REQUIRED")
        self.assertIn("PO_TOTAL_MISMATCH",[x["code"] for x in out["reconciliation"]["findings"]])
    def test_missing_field_abstains(self):
        invoice=fixture("invoice_001.json"); invoice["text"]="ACME supplies"
        out=run(invoice,fixture("po_001.json"),fixture("contract_001.json"))
        self.assertEqual(out["reconciliation"]["decision"],"REVIEW_REQUIRED")
        self.assertIn("total",out["reconciliation"]["abstentions"])
if __name__=="__main__": unittest.main()
