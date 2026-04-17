import asyncio

from temporalio.client import Client
from temporalio.worker import Worker

from app.temporal.workflows.order_workflow import Workflow
from app.temporal.activities.order_activities import delivery_activity, payment_activity


async def main():
    client = await Client.connect("127.0.0.1:7233")
    print("Worker connected")

    worker = Worker(
        client,
        task_queue="tasks",
        workflows=[Workflow],
        activities=[payment_activity, delivery_activity],
    )

    print("Worker started...")
    await worker.run()


if __name__ == "__main__":
    asyncio.run(main())