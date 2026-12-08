
-- ============================================================
-- ONLINE RETAIL DATA PLATFORM
-- WAREHOUSE VALIDATION QUERIES
-- ============================================================

-- 1. Check record counts in all seven staging tables

SELECT 'categories' AS table_name, COUNT(*) AS record_count
FROM staging.categories

UNION ALL

SELECT 'customers', COUNT(*) FROM staging.customers

UNION ALL

SELECT 'addresses', COUNT(*) FROM staging.addresses

UNION ALL

SELECT 'products', COUNT(*) FROM staging.products

UNION ALL

SELECT 'orders', COUNT(*) FROM staging.orders

UNION ALL

SELECT 'order_items', COUNT(*) FROM staging.order_items

UNION ALL

SELECT 'payments', COUNT(*) FROM staging.payments

ORDER BY table_name;


-- 2. Check for duplicate primary keys in staging tables

SELECT 'categories' AS table_name,
       COUNT(*) - COUNT(DISTINCT category_id) AS duplicate_count
FROM staging.categories

UNION ALL

SELECT 'customers',
       COUNT(*) - COUNT(DISTINCT customer_id)
FROM staging.customers

UNION ALL

SELECT 'addresses',
       COUNT(*) - COUNT(DISTINCT address_id)
FROM staging.addresses

UNION ALL

SELECT 'products',
       COUNT(*) - COUNT(DISTINCT product_id)
FROM staging.products

UNION ALL

SELECT 'orders',
       COUNT(*) - COUNT(DISTINCT order_id)
FROM staging.orders

UNION ALL

SELECT 'order_items',
       COUNT(*) - COUNT(DISTINCT order_item_id)
FROM staging.order_items

UNION ALL

SELECT 'payments',
       COUNT(*) - COUNT(DISTINCT payment_id)
FROM staging.payments

ORDER BY table_name;


-- 3. Review ETL watermark records

SELECT
    table_name,
    last_successful_updated_at,
    last_successful_run_at,
    rows_read,
    rows_loaded,
    updated_at
FROM staging.etl_watermarks
ORDER BY table_name;