import os
from fastapi import FastAPI,Header,HTTPException
from pydantic import BaseModel,Field
from agents.orchestrator import Orchestrator
from memory.store import MemoryStore
from security.policy import validate_message,authorize_approval
from security.audit import audit
from ops.logging_config import configure_logging,get_logger
configure_logging(); log=get_logger(__name__)
app=FastAPI(title="SupportDesk Multi-Agent API",version="1.0.0")
memory=MemoryStore(os.getenv("DATABASE_PATH","/tmp/supportdesk-memory.sqlite3"))
orchestrator=Orchestrator()
class ChatRequest(BaseModel):
 session_id:str=Field(min_length=1,max_length=80)
 message:str=Field(min_length=1,max_length=4000)
class ApprovalRequest(BaseModel):
 reason:str=Field(min_length=5,max_length=500)
@app.get("/health")
def health(): return {"status":"ok","service":"supportdesk"}
@app.post("/v1/chat")
def chat(body:ChatRequest,x_customer_id:str=Header(default="demo-customer"),x_scopes:str=Header(default="support:read")):
 try: validate_message(body.message)
 except ValueError as e: raise HTTPException(400,str(e)) from e
 if not x_customer_id or len(x_customer_id)>100: raise HTTPException(401,"Invalid identity")
 ctx=memory.get(body.session_id,x_customer_id)
 result=orchestrator.handle(body.message,x_customer_id,set(x_scopes.split()),ctx)
 memory.append(body.session_id,x_customer_id,body.message,result.model_dump())
 audit("chat.completed",actor=x_customer_id,session_id=body.session_id,outcome=result.status,agent=result.agent)
 log.info("request_completed",extra={"session_id":body.session_id,"agent":result.agent})
 return result.model_dump()
@app.post("/v1/refunds/{request_id}/approve")
def approve(request_id:str,body:ApprovalRequest,x_customer_id:str=Header(default="demo-agent"),x_scopes:str=Header(default="")):
 try:
  authorize_approval(set(x_scopes.split()),x_customer_id)
  result=orchestrator.approve_refund(request_id,x_customer_id,body.reason)
 except PermissionError as e: raise HTTPException(403,"Approval permission required") from e
 except KeyError as e: raise HTTPException(404,"Pending refund not found") from e
 except ValueError as e: raise HTTPException(409,"Refund is no longer pending") from e
 audit("refund.approved",actor=x_customer_id,request_id=request_id)
 return result
