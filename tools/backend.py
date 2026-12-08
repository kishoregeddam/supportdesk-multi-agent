"""Synthetic backend; replace with least-privilege service adapters."""
from threading import RLock
from uuid import uuid4
_lock=RLock()
ORDERS={
 "ORD-1001":{"id":"ORD-1001","customer_id":"cust_1001","status":"processing","total":79.90,"currency":"USD","items":["Wireless mouse"]},
 "ORD-1002":{"id":"ORD-1002","customer_id":"cust_1002","status":"shipped","total":129.00,"currency":"USD","items":["Keyboard"]},
 "ORD-1003":{"id":"ORD-1003","customer_id":"cust_1001","status":"delivered","total":49.00,"currency":"USD","items":["USB-C hub"]}}
SHIPMENTS={"ORD-1001":{"status":"label_created","carrier":"DemoShip","tracking_id":"TRK-7001","eta":"2026-12-12"},"ORD-1002":{"status":"in_transit","carrier":"DemoShip","tracking_id":"TRK-7002","eta":"2026-12-10"}}
REFUNDS={}
def owned_order(oid,cid):
    row=ORDERS.get(oid)
    if not row or row["customer_id"]!=cid: raise KeyError(oid)
    return dict(row)
def shipment(oid,cid):
    owned_order(oid,cid)
    if oid not in SHIPMENTS: raise KeyError(oid)
    return dict(SHIPMENTS[oid])
def create_refund(oid,cid,reason):
    owned_order(oid,cid)
    with _lock:
        rid="RFD-"+uuid4().hex[:10].upper()
        row={"request_id":rid,"order_id":oid,"customer_id":cid,"reason":reason,"status":"pending_approval","approved_by":None}
        REFUNDS[rid]=row
        return dict(row)
def approve_refund(rid,approver,reason):
    with _lock:
        row=REFUNDS.get(rid)
        if not row: raise KeyError(rid)
        if row["status"]!="pending_approval": raise ValueError("Refund is not pending")
        row.update(status="approved_simulated",approved_by=approver,approval_reason=reason)
        return dict(row)
