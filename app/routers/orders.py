from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import Order
from app.schemas import OrderCreate, OrderResponse
from app.temporal_client import TemporalManager

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/", response_model=OrderResponse)
async def create_order(order_data: OrderCreate, db: AsyncSession = Depends(get_db)):
    new_order = Order(item_name=order_data.item_name, price=order_data.price, status="PENDING",)
    db.add(new_order)
    await db.commit()
    await db.refresh(new_order)

    client = TemporalManager.get_client()
    workflow_id = f"order-processing-{new_order.id}"

    await client.start_workflow(
        "Workflow",
        arg=new_order.id,
        id=workflow_id,
        task_queue="tasks",
    )

    return new_order
