from pydantic import BaseModel


class PaymentRequest(BaseModel):
    order_id: str
    amount: float


class DeliveryRequest(BaseModel):
    order_id: str
    address: str = "Test Address"