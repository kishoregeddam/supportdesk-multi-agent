from tools.backend import owned_order,shipment,create_refund,approve_refund
from tools.models import OrderLookupInput,RefundRequestInput,RefundApprovalInput
def get_order(order_id,customer_id):
    a=OrderLookupInput(order_id=order_id,customer_id=customer_id); return owned_order(a.order_id,a.customer_id)
def get_shipment(order_id,customer_id):
    a=OrderLookupInput(order_id=order_id,customer_id=customer_id); return shipment(a.order_id,a.customer_id)
def create_refund_request(order_id,customer_id,reason):
    a=RefundRequestInput(order_id=order_id,customer_id=customer_id,reason=reason); return create_refund(a.order_id,a.customer_id,a.reason)
def approve_refund_request(request_id,approver_id,reason):
    a=RefundApprovalInput(request_id=request_id,approver_id=approver_id,reason=reason); return approve_refund(a.request_id,a.approver_id,a.reason)
