import re,logging
from agents.schemas import AgentResult
from agents.order_agent import OrderAgent
from agents.shipment_agent import ShipmentAgent
from agents.refund_agent import RefundAgent
from agents.bedrock_router import BedrockIntentClassifier
from security.audit import audit
log=logging.getLogger(__name__)
class Orchestrator:
    def __init__(self,use_bedrock=True):
        self.order=OrderAgent(); self.shipment=ShipmentAgent(); self.refund=RefundAgent()
        self.classifier=BedrockIntentClassifier.from_env() if use_bedrock else None
    def route(self,message):
        t=message.lower()
        if re.search(r"\b(refund|return|money back|reimburse|cancel.*order)\b",t): return "refund"
        if re.search(r"\b(track|tracking|delivery|delivered|shipment|where.*package|courier)\b",t): return "shipment"
        if re.search(r"\b(order|purchase|item|product|receipt|status)\b",t): return "order"
        return "general"
    def handle(self,message,customer_id,scopes,context):
        agent=None
        if self.classifier:
            try: agent=self.classifier.classify(message)
            except Exception: log.exception("bedrock_classification_failed; using deterministic router")
        agent=agent or self.route(message)
        audit("agent.routed",actor=customer_id,agent=agent)
        if agent=="order": return self.order.handle(message,customer_id,scopes)
        if agent=="shipment": return self.shipment.handle(message,customer_id,scopes)
        if agent=="refund": return self.refund.handle(message,customer_id,scopes)
        return AgentResult(agent="general",status="needs_information",message="I can help with orders, shipment tracking and refunds. What would you like to know?")
    def approve_refund(self,request_id,approver,reason): return self.refund.approve(request_id,approver,reason)
