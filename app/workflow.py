from datetime import timedelta
from temporalio import workflow

with workflow.unsafe.imports_passed_through():
    from app.activities import payment_activity, delivery_activity

@workflow.defn
class Workflow:
    @workflow.run
    async def run(self, order_id: str) -> str:
        workflow.logger.info(f"Workflow for order {order_id}")
        try:
            transaction_id = await workflow.execute_activity(
                payment_activity,
                order_id,
                start_to_close_timeout=timedelta(seconds=10),
            )

            tracking_code = await workflow.execute_activity(
                delivery_activity,
                order_id,
                start_to_close_timeout=timedelta(seconds=10),
            )

            result_msg = f"Order {order_id} done! transaction: {transaction_id}, track: {tracking_code}"
            workflow.logger.info(result_msg)
            return result_msg

        except Exception as e:
            workflow.logger.error(f"Error: {e}")
            return f"Error for order: {order_id}"