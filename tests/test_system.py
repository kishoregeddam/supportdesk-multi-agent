import pytest
from agents.orchestrator import Orchestrator
from memory.store import MemoryStore
from tools.customer_tools import get_order
from security.policy import authorize_approval,validate_message
def test_customer_boundary():
 assert get_order("ORD-1001","cust_1001")["id"]=="ORD-1001"
 with pytest.raises(KeyError): get_order("ORD-1001","cust_1002")
def test_routes():
 o=Orchestrator()
 assert o.route("track ORD-1001")=="shipment"
 assert o.route("refund ORD-1001")=="refund"
 assert o.route("order status ORD-1001")=="order"
def test_refund_approval_gate():
 o=Orchestrator(); r=o.handle("refund ORD-1003","cust_1001",{"support:refund:request"},[])
 assert r.status=="pending_approval"; rid=r.data["refund_request"]["request_id"]
 with pytest.raises(PermissionError): authorize_approval({"support:read"},"reviewer")
 assert o.approve_refund(rid,"reviewer","Verified customer request")["status"]=="approved_simulated"
 with pytest.raises(ValueError): o.approve_refund(rid,"reviewer","Duplicate approval")
def test_memory_partition(tmp_path):
 m=MemoryStore(str(tmp_path/"m.db")); m.append("s","c1","hello",{"status":"ok"})
 assert len(m.get("s","c1"))==1 and m.get("s","c2")==[]
def test_validation():
 with pytest.raises(ValueError): validate_message("")
 with pytest.raises(ValueError): validate_message("x"*4001)
def test_refund_scope():
 assert Orchestrator().handle("refund ORD-1003","cust_1001",{"support:read"},[]).status=="refused"
