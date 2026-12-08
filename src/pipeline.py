
import pandas as pd
from sqlalchemy import create_engine

from src.config import get_database_url
from src.db import create_warehouse_engine
from src.extract import (
    SOURCE_TABLES,
    extract_table,
)
from src.load import load_dataframe
from src.logger import get_logger
from src.retry import retry_operation
from src.watermark import get_watermark, save_watermark

logger = get_logger()


def create_source_engine():
    """Create a read-only connection to the source database."""

    source_url = get_database_url("SOURCE").update_query_dict(
        {"sslmode": "require"}
    )

    return create_engine(
        source_url,
        connect_args={
            "options": "-c default_transaction_read_only=on"
        },
        pool_pre_ping=True,
        pool_recycle=1800,
    )


def process_table(source_engine, warehouse_engine, table_name):
    """Extract and load one source table."""

    watermark = get_watermark(
        warehouse_engine, table_name
    )

    rows_read = 0
    rows_loaded = 0
    latest_updated_at = None

    with source_engine.connect() as source_connection:

        extracted_data = extract_table(
            source_connection,
            table_name,
            watermark,
        )

        if table_name == "order_items":

            for chunk in extracted_data:
                rows_read += len(chunk)

                if not chunk.empty:
                    chunk_max = chunk["updated_at"].max()

                    if pd.notna(chunk_max):
                        if (
                            latest_updated_at is None
                            or chunk_max > latest_updated_at
                        ):
                            latest_updated_at = chunk_max

                    rows_loaded += load_dataframe(
                        warehouse_engine,
                        table_name,
                        chunk,
                    )

        else:
            dataframe = extracted_data
            rows_read = len(dataframe)

            if not dataframe.empty:
                latest_updated_at = dataframe[
                    "updated_at"
                ].max()

                rows_loaded = load_dataframe(
                    warehouse_engine,
                    table_name,
                    dataframe,
                )

    # Save the watermark only after the complete table load succeeds.
    save_watermark(
        warehouse_engine,
        table_name,
        latest_updated_at,
        rows_read,
        rows_loaded,
    )

    logger.info(
        f"{table_name}: Completed. "
        f"Rows read: {rows_read}; Rows loaded: {rows_loaded}."
    )


def run_pipeline():
    """Execute the complete retail ETL pipeline."""

    logger.info("ONLINE RETAIL ETL PIPELINE STARTED")

    source_engine = None
    warehouse_engine = None

    try:
        source_engine = create_source_engine()
        warehouse_engine = create_warehouse_engine()

        for table_name in sorted(SOURCE_TABLES):

            retry_operation(
                operation=lambda name=table_name: process_table(
                    source_engine,
                    warehouse_engine,
                    name,
                ),
                operation_name=f"ETL: {table_name}",
                max_attempts=3,
                delay_seconds=2,
            )

        logger.info("ALL SOURCE TABLES PROCESSED SUCCESSFULLY")

    except Exception:
        logger.exception("ETL PIPELINE FAILED.")
        raise

    finally:
        if source_engine is not None:
            source_engine.dispose()

        if warehouse_engine is not None:
            warehouse_engine.dispose()

        logger.info("ETL PIPELINE FINISHED")


if __name__ == "__main__":
    run_pipeline()
