from temporalio.client import Client
import asyncio

class TemporalManager:
    client: Client | None = None

    @classmethod
    async def connect(cls, target_host: str = "127.0.0.1:7233"):
        if not cls.client:
            for attempt in range(5):
                try:
                    cls.client = await Client.connect(target_host)
                    print(f"Connected to Temporal server at {target_host}")
                    break
                except Exception as e:
                    print(f"Attempt {attempt + 1}: Failed to connect to Temporal server at {target_host}. Error: {e}")
                    await asyncio.sleep(3)

    @classmethod
    def get_client(cls) -> Client:
        if not cls.client:
            raise RuntimeError("Temporal client is not connected. Call connect() first.")
        return cls.client
