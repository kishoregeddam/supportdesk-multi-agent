import re
from agents.schemas import AgentResult
from tools.customer_tools import create_refund_request,approve_refund_request
class RefundAgent:
    system_prompt="Refund specialist. Create pending requests only; never approve them."
    def handle(self,message,customer_id,scopes):
        if "support:refund:request" not in scopes: return AgentResult(agent="refund",status="refused",message="Refund request permission is required.")
        m=re.search(r"ORD-[0-9]{4,8}",message.upper())
        if not m: return AgentResult(agent="refund",status="needs_information",message="Please provide the order number for the refund request.")
        try: row=create_refund_request(m.group(),customer_id,message[:500])
        except KeyError: return AgentResult(agent="refund",status="needs_information",message="I couldn't verify that order for this customer.")
        return AgentResult(agent="refund",status="pending_approval",message="Your request is recorded and awaiting authorized human review.",data={"refund_request":row})
    def approve(self,request_id,approver,reason): return approve_refund_request(request_id,approver,reason)
