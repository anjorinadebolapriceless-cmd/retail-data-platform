
WITH date_bounds AS (
    SELECT
        MIN(order_date::DATE) AS min_date,
        MAX(order_date::DATE) AS max_date
    FROM {{ ref('stg_orders') }}
),

date_spine AS (
    SELECT
        generated_date::DATE AS date_day
    FROM date_bounds,
    LATERAL GENERATE_SERIES(
        min_date,
        max_date,
        INTERVAL '1 day'
    ) AS generated_date
)

SELECT
    MD5(CAST(date_day AS VARCHAR)) AS date_key,
    date_day,
    EXTRACT(YEAR FROM date_day)::INTEGER AS year,
    EXTRACT(QUARTER FROM date_day)::INTEGER AS quarter,
    EXTRACT(MONTH FROM date_day)::INTEGER AS month_number,
    TO_CHAR(date_day, 'Month') AS month_name,
    EXTRACT(DAY FROM date_day)::INTEGER AS day_of_month,
    EXTRACT(DOW FROM date_day)::INTEGER AS day_of_week,
    TO_CHAR(date_day, 'Day') AS day_name,
    CASE
        WHEN EXTRACT(DOW FROM date_day) IN (0, 6)
        THEN TRUE
        ELSE FALSE
    END AS is_weekend
FROM date_spine
