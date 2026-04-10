from pydantic import BaseModel


class OrderCreate(BaseModel):
    item_name: str
    price: float


class OrderResponse(BaseModel):
    id: str
    status: str

    class Config:
        from_attributes = True


class PaymentRequest(BaseModel):  # мок
    order_id: str
    amount: float


class DeliveryRequest(BaseModel):
    order_id: str
    address: str = "Test Address"
