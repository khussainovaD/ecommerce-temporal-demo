from sqlalchemy.ext.asyncio import AsyncSession
from app.models.order import Order
from app.schemas.order import OrderCreate
from app.temporal.client import TemporalManager


class OrderService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_order(self, data: OrderCreate) -> Order:
        order = Order(item_name=data.item_name, price=data.price, status="PENDING")
        self.db.add(order)
        await self.db.commit()
        await self.db.refresh(order)

        client = TemporalManager.get_client()
        await client.start_workflow(
            "Workflow",
            arg=order.id,
            id=f"order-processing-{order.id}",
            task_queue="tasks",
        )
        return order