
from sqlalchemy import text
from src.logger import get_logger

logger = get_logger()

# Approved warehouse tables and their primary keys.
TABLE_PRIMARY_KEYS = {
    "categories": "category_id",
    "customers": "customer_id",
    "addresses": "address_id",
    "products": "product_id",
    "orders": "order_id",
    "order_items": "order_item_id",
    "payments": "payment_id",
}


def load_dataframe(warehouse_engine, table_name, dataframe):
    """Insert or update records in a warehouse staging table."""

    if table_name not in TABLE_PRIMARY_KEYS:
        raise ValueError(f"Unapproved warehouse table: {table_name}")

    if dataframe.empty:
        logger.info(f"{table_name}: No records to load.")
        return 0

    primary_key = TABLE_PRIMARY_KEYS[table_name]
    columns = list(dataframe.columns)

    if primary_key not in columns:
        raise ValueError(
            f"Primary key {primary_key} missing from {table_name} data."
        )

    column_sql = ", ".join(f'"{column}"' for column in columns)
    value_sql = ", ".join(f":{column}" for column in columns)

    update_columns = [
        column for column in columns
        if column != primary_key
    ]

    update_sql = ", ".join(
        f'"{column}" = EXCLUDED."{column}"'
        for column in update_columns
    )

    sql = f"""
        INSERT INTO staging."{table_name}" ({column_sql})
        VALUES ({value_sql})
        ON CONFLICT ("{primary_key}")
        DO UPDATE SET {update_sql}
    """

    records = (
    dataframe.astype(object)
    .where(dataframe.notna(), None)
    .to_dict(orient="records")
)

    try:
        with warehouse_engine.begin() as connection:
            connection.execute(text(sql), records)

        rows_loaded = len(records)

        logger.info(
            f"{table_name}: {rows_loaded} records inserted or updated."
        )

        return rows_loaded

    except Exception:
        logger.exception(f"{table_name}: Warehouse loading failed.")
        raise
