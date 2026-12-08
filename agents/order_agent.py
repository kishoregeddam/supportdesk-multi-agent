import re
from agents.schemas import AgentResult
from tools.customer_tools import get_order
class OrderAgent:
    system_prompt="Order specialist. Only call get_order; verify authenticated customer ownership."
    def handle(self,message,customer_id,scopes):
        if "support:read" not in scopes: return AgentResult(agent="order",status="refused",message="Order lookup permission is required.")
        m=re.search(r"ORD-[0-9]{4,8}",message.upper())
        if not m: return AgentResult(agent="order",status="needs_information",message="Please provide your order number (e.g. ORD-1001).")
        try: row=get_order(m.group(),customer_id)
        except KeyError: return AgentResult(agent="order",status="needs_information",message="I couldn't find that order for this customer.")
        return AgentResult(agent="order",status="completed",message=f"Order {row['id']} is {row['status']}.",data={"order":row})
