from datetime import timedelta
from temporalio import workflow
from temporalio.common import RetryPolicy

with workflow.unsafe.imports_passed_through():
    from app.activities import payment_activity, delivery_activity


@workflow.defn
class Workflow:
    @workflow.run
    async def run(self, order_id: str) -> str:
        workflow.logger.info(f"Workflow for order {order_id}")

        retry_policy = RetryPolicy(
            initial_interval=timedelta(seconds=1),
            maximum_interval=timedelta(seconds=10),
            maximum_attempts=5,
        )

        transaction_id = await workflow.execute_activity(
            payment_activity,
            order_id,
            start_to_close_timeout=timedelta(seconds=10),
            retry_policy=retry_policy,
        )

        tracking_code = await workflow.execute_activity(
            delivery_activity,
            order_id,
            start_to_close_timeout=timedelta(seconds=10),
            retry_policy=retry_policy,
        )

        result_msg = f"Order {order_id} done! transaction: {transaction_id}, track: {tracking_code}"
        workflow.logger.info(result_msg)
        return result_msg