
{{
    config(
        materialized='incremental',
        unique_key='order_item_id',
        incremental_strategy='delete+insert'
    )
}}

SELECT
    oi.order_item_id,
    oi.order_id,

    MD5(CAST(o.customer_id AS VARCHAR)) AS customer_key,
    MD5(CAST(oi.product_id AS VARCHAR)) AS product_key,
    MD5(CAST(p.category_id AS VARCHAR)) AS category_key,
    MD5(CAST(o.order_date::DATE AS VARCHAR)) AS date_key,

    o.customer_id,
    oi.product_id,
    p.category_id,

    o.order_date,
    o.status AS order_status,

    oi.quantity,
    oi.unit_price,
    oi.discount_pct,

    oi.quantity * oi.unit_price AS gross_amount,

    oi.quantity * oi.unit_price
        * COALESCE(oi.discount_pct, 0) / 100.0
        AS discount_amount,

    oi.quantity * oi.unit_price
        * (1 - COALESCE(oi.discount_pct, 0) / 100.0)
        AS net_amount,

    oi.created_at,
    GREATEST(
        oi.updated_at,
        o.updated_at,
        p.updated_at
    ) AS updated_at

FROM {{ ref('stg_order_items') }} oi

INNER JOIN {{ ref('stg_orders') }} o
    ON oi.order_id = o.order_id

INNER JOIN {{ ref('stg_products') }} p
    ON oi.product_id = p.product_id

{% if is_incremental() %}
WHERE GREATEST(
    oi.updated_at,
    o.updated_at,
    p.updated_at
) >= (
    SELECT COALESCE(
        MAX(updated_at),
        '1900-01-01'::TIMESTAMPTZ
    )
    FROM {{ this }}
)
{% endif %}
