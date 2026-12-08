
import time

from src.logger import get_logger

logger = get_logger()


def retry_operation(
    operation,
    operation_name="Database operation",
    max_attempts=3,
    delay_seconds=2,
):
    """
    Retry an operation when it fails temporarily.
    """

    for attempt in range(1, max_attempts + 1):
        try:
            logger.info(
                f"{operation_name}: Attempt {attempt} of {max_attempts}"
            )

            result = operation()

            logger.info(f"{operation_name}: Completed successfully.")

            return result

        except Exception as error:
            logger.warning(
                f"{operation_name}: Attempt {attempt} failed. "
                f"Error: {error}"
            )

            if attempt == max_attempts:
                logger.error(
                    f"{operation_name}: All retry attempts exhausted."
                )
                raise

            time.sleep(delay_seconds)
