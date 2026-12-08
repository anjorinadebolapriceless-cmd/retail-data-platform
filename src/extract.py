
import pandas as pd
from sqlalchemy import text

from src.logger import get_logger

logger = get_logger()

# Only these seven approved source tables can be extracted.
SOURCE_TABLES = {
    "categories",
    "customers",
    "addresses",
    "products",
    "orders",
    "order_items",
    "payments",
}

# Small reference tables use full extraction.
FULL_LOAD_TABLES = {"categories", "products"}

# Large table is extracted in batches.
CHUNKED_TABLES = {"order_items"}

CHUNK_SIZE = 5000


def build_extraction_query(table_name, watermark=None):
    """Build a safe extraction query for an approved source table."""

    if table_name not in SOURCE_TABLES:
        raise ValueError(f"Unapproved source table: {table_name}")

    query = f'SELECT * FROM shop."{table_name}"'

    # Categories and products always receive full loads.
    if table_name not in FULL_LOAD_TABLES and watermark is not None:
        query += " WHERE updated_at >= :watermark"

    query += " ORDER BY updated_at"

    return text(query)


def extract_table(source_connection, table_name, watermark=None):
    """
    Extract records from the source database.

    Returns a DataFrame for normal tables and a chunk iterator
    for order_items.
    """

    query = build_extraction_query(table_name, watermark)

    params = {}

    if table_name not in FULL_LOAD_TABLES and watermark is not None:
        params["watermark"] = watermark

    logger.info(f"Starting extraction: {table_name}")

    if table_name in CHUNKED_TABLES:
        chunks = pd.read_sql_query(
            query,
            source_connection,
            params=params,
            chunksize=CHUNK_SIZE,
        )

        logger.info(
            f"{table_name}: extraction configured in "
            f"batches of {CHUNK_SIZE} records."
        )

        return chunks

    dataframe = pd.read_sql_query(
        query,
        source_connection,
        params=params,
    )

    logger.info(
        f"{table_name}: {len(dataframe)} records extracted."
    )

    return dataframe
