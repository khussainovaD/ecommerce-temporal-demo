import asyncio
import httpx


async def create_order(client: httpx.AsyncClient, index: int) -> None:
    response = await client.post(
        "http://127.0.0.1:8000/orders/",
        json={"item_name": f"Test {index}", "price": 10.0},
    )
    data = response.json()
    print(f"[{index}] Created order: id={data['id']}, status={data['status']}")


async def main() -> None:
    async with httpx.AsyncClient() as client:
        tasks = [create_order(client, i) for i in range(1, 11)]
        await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())
