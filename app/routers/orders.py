from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import Order
from app.schemas import OrderCreate, OrderResponse

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/", response_model=OrderResponse)
async def create_order(order_data: OrderCreate, db: AsyncSession = Depends(get_db)):
    new_order = Order(status="PENDING")
    db.add(new_order)
    await db.commit()
    await db.refresh(new_order)

    # workflow_id = await temporal_client.start_workflow(...)

    return new_order
