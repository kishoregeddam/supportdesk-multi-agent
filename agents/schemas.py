from typing import Literal
from pydantic import BaseModel,Field
class AgentResult(BaseModel):
    agent:Literal["order","shipment","refund","general"]
    status:Literal["completed","pending_approval","needs_information","refused"]
    message:str
    data:dict=Field(default_factory=dict)
