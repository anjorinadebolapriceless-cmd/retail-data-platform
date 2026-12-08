
-- ETL watermark table
-- Stores the last successful extraction timestamp for each source table.

CREATE TABLE IF NOT EXISTS staging.etl_watermarks (
    table_name TEXT PRIMARY KEY,
    last_successful_updated_at TIMESTAMPTZ,
    last_successful_run_at TIMESTAMPTZ,
    rows_read BIGINT DEFAULT 0,
    rows_loaded BIGINT DEFAULT 0,
    updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);
