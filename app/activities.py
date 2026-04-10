import httpx
from temporalio import activity 

@activity.defn
async def payment_activity(order_id: str) -> str:
    print(f"Payment process for order: {order_id}...")
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://127.0.0.1:8000/api/external/pay",
            json={"order_id": order_id, "amount": 1000.0}
        )
        if response.status_code != 200:
            print(f"Payment error {response.status_code}")
            raise Exception(f"Payment failed: {response.text}")

        data = response.json()
        print("Successfull payment!", data)
        return data["transaction_id"]
    
@activity.defn
async def delivery_activity(order_id: str) -> str:
    print(f"Shipping process for order: {order_id}...")
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://127.0.0.1:8000/api/external/ship",
            json={"order_id": order_id, "address": "Test Address"}
        )
        if response.status_code != 200:
            print(f"Delivery error {response.status_code}")
            raise Exception(f"Delivery failed: {response.text}")

        data = response.json()
        print("Successfull delivery!", data)
        return data["tracking_code"]
        