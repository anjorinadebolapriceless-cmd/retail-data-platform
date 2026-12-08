
from src.retry import retry_operation

attempts = 0


def temporary_operation():
    global attempts
    attempts += 1

    if attempts < 3:
        raise ConnectionError("Temporary connection problem")

    return "Operation completed successfully!"


result = retry_operation(
    operation=temporary_operation,
    operation_name="Retry mechanism test",
    max_attempts=3,
    delay_seconds=1,
)

print(result)
