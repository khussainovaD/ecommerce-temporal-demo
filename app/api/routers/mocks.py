import random
import asyncio
from fastapi import APIRouter, HTTPException
from app.schemas import PaymentRequest, DeliveryRequest

router = APIRouter(prefix="/api/external", tags=["Mock External Services"])


@router.post("/pay")
async def process_payment(request: PaymentRequest):
    await asyncio.sleep(1) 
    
    if random.random() < 0.3:
        raise HTTPException(status_code=400, detail="Insufficient funds or bank error")
    
    return {"status": "success", "transaction_id": f"txn_{random.randint(1000, 9999)}"}


@router.post("/ship")
async def process_delivery(request: DeliveryRequest):
    await asyncio.sleep(1)
  
    if random.random() < 0.1:
        raise HTTPException(status_code=503, detail="Courier service unavailable")
    
    return {"status": "shipped", "tracking_code": f"trk_{random.randint(1000, 9999)}"}