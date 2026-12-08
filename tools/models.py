from pydantic import BaseModel,Field
class OrderLookupInput(BaseModel):
    order_id:str=Field(pattern=r"^ORD-[0-9]{4,8}$")
    customer_id:str=Field(min_length=1,max_length=100)
class RefundRequestInput(OrderLookupInput):
    reason:str=Field(min_length=3,max_length=500)
class RefundApprovalInput(BaseModel):
    request_id:str
    approver_id:str
    reason:str=Field(min_length=5,max_length=500)
