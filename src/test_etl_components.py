
from datetime import datetime, timezone

import pandas as pd
from sqlalchemy import text

from src.db import create_warehouse_engine
from src.load import load_dataframe
from src.watermark import get_watermark, save_watermark

TEST_ID = 987654321
TEST_TABLE = "categories"

engine = create_warehouse_engine()
test_time = datetime.now(timezone.utc)

test_data = pd.DataFrame([{
    "category_id": TEST_ID,
    "category_name": "ETL_COMPONENT_TEST",
    "description": "Temporary ETL component test",
    "created_at": test_time,
    "updated_at": test_time,
}])

try:
    # First load: insert the test record.
    load_dataframe(engine, TEST_TABLE, test_data)

    # Second load: update the same record.
    load_dataframe(engine, TEST_TABLE, test_data)

    with engine.connect() as connection:
        count = connection.execute(
            text("""
                SELECT COUNT(*)
                FROM staging.categories
                WHERE category_id = :test_id
            """),
            {"test_id": TEST_ID},
        ).scalar_one()

    assert count == 1, "Duplicate records were detected."

    print("UPSERT TEST: PASSED — no duplicate records.")

    # Test watermark storage and retrieval.
    save_watermark(
        engine,
        TEST_TABLE,
        test_time,
        rows_read=1,
        rows_loaded=1,
    )

    retrieved_watermark = get_watermark(engine, TEST_TABLE)

    assert retrieved_watermark is not None

    print("WATERMARK TEST: PASSED — timestamp retrieved.")

finally:
    # Remove the temporary test record and watermark.
    with engine.begin() as connection:
        connection.execute(
            text("""
                DELETE FROM staging.categories
                WHERE category_id = :test_id
            """),
            {"test_id": TEST_ID},
        )

        connection.execute(
            text("""
                DELETE FROM staging.etl_watermarks
                WHERE table_name = :table_name
            """),
            {"table_name": TEST_TABLE},
        )

    engine.dispose()
    print("TEST CLEANUP: COMPLETED.")
