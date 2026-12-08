import re
from agents.schemas import AgentResult
from tools.customer_tools import get_shipment
class ShipmentAgent:
    system_prompt="Shipment specialist. Only call get_shipment; verify authenticated customer ownership."
    def handle(self,message,customer_id,scopes):
        if "support:read" not in scopes: return AgentResult(agent="shipment",status="refused",message="Shipment lookup permission is required.")
        m=re.search(r"ORD-[0-9]{4,8}",message.upper())
        if not m: return AgentResult(agent="shipment",status="needs_information",message="Please provide your order number for tracking.")
        try: row=get_shipment(m.group(),customer_id)
        except KeyError: return AgentResult(agent="shipment",status="needs_information",message="No shipment is available for that customer and order.")
        return AgentResult(agent="shipment",status="completed",message=f"Shipment status: {row['status']}.",data={"shipment":row})
