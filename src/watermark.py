
from sqlalchemy import text
from src.logger import get_logger

logger = get_logger()

ALLOWED_TABLES = {
    "categories",
    "customers",
    "addresses",
    "products",
    "orders",
    "order_items",
    "payments",
}


def get_watermark(warehouse_engine, table_name):
    """Retrieve the last successful extraction timestamp."""

    if table_name not in ALLOWED_TABLES:
        raise ValueError(f"Unapproved table: {table_name}")

    query = text("""
        SELECT last_successful_updated_at
        FROM staging.etl_watermarks
        WHERE table_name = :table_name
    """)

    with warehouse_engine.connect() as connection:
        result = connection.execute(
            query, {"table_name": table_name}
        ).scalar_one_or_none()

    logger.info(
        f"{table_name}: Retrieved watermark: {result}"
    )

    return result


def save_watermark(
    warehouse_engine,
    table_name,
    latest_updated_at,
    rows_read,
    rows_loaded,
):
    """Save the watermark after a successful table load."""

    if table_name not in ALLOWED_TABLES:
        raise ValueError(f"Unapproved table: {table_name}")

    query = text("""
        INSERT INTO staging.etl_watermarks (
            table_name,
            last_successful_updated_at,
            last_successful_run_at,
            rows_read,
            rows_loaded,
            updated_at
        )
        VALUES (
            :table_name,
            :latest_updated_at,
            CURRENT_TIMESTAMP,
            :rows_read,
            :rows_loaded,
            CURRENT_TIMESTAMP
        )
        ON CONFLICT (table_name)
        DO UPDATE SET
            last_successful_updated_at = COALESCE(
                EXCLUDED.last_successful_updated_at,
                staging.etl_watermarks.last_successful_updated_at
            ),
            last_successful_run_at = CURRENT_TIMESTAMP,
            rows_read = EXCLUDED.rows_read,
            rows_loaded = EXCLUDED.rows_loaded,
            updated_at = CURRENT_TIMESTAMP
    """)

    with warehouse_engine.begin() as connection:
        connection.execute(
            query,
            {
                "table_name": table_name,
                "latest_updated_at": latest_updated_at,
                "rows_read": rows_read,
                "rows_loaded": rows_loaded,
            },
        )

    logger.info(
        f"{table_name}: Watermark saved successfully."
    )
