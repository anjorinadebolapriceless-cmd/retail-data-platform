
/*
=========================================================
ONLINE RETAIL DATA PLATFORM
BUSINESS ANALYSIS QUERIES
=========================================================

Schema: analytics

Queries:
1. Monthly revenue and previous-month comparison
2. Top 5 products by revenue within each category
3. Customer lifetime value and customer tier
4. Payment success rate by payment method
5. New versus returning customers each month
*/


/* =======================================================
   QUESTION 1:
   What is the monthly revenue, and how does it compare
   with the previous month?

   Technique: CTE + LAG()
   ======================================================= */

WITH monthly_revenue AS (
    SELECT
        DATE_TRUNC('month', order_date)::DATE AS revenue_month,
        SUM(net_amount) AS total_revenue
    FROM analytics.fact_order_items
    GROUP BY DATE_TRUNC('month', order_date)::DATE
),
revenue_comparison AS (
    SELECT
        revenue_month,
        total_revenue,
        LAG(total_revenue) OVER (
            ORDER BY revenue_month
        ) AS previous_month_revenue
    FROM monthly_revenue
)
SELECT
    revenue_month,
    ROUND(total_revenue, 2) AS total_revenue,
    ROUND(previous_month_revenue, 2) AS previous_month_revenue,
    ROUND(
        total_revenue - previous_month_revenue,
        2
    ) AS revenue_change,
    ROUND(
        (
            (total_revenue - previous_month_revenue)
            / NULLIF(previous_month_revenue, 0)
        ) * 100,
        2
    ) AS percentage_change
FROM revenue_comparison
ORDER BY revenue_month;


/* =======================================================
   QUESTION 2:
   What are the top 5 products by revenue within each
   category?

   Technique: ROW_NUMBER() window function
   ======================================================= */

WITH product_revenue AS (
    SELECT
        c.category_name,
        p.product_id,
        p.product_name,
        SUM(f.net_amount) AS total_revenue
    FROM analytics.fact_order_items f
    INNER JOIN analytics.dim_products p
        ON f.product_key = p.product_key
    INNER JOIN analytics.dim_categories c
        ON f.category_key = c.category_key
    GROUP BY
        c.category_name,
        p.product_id,
        p.product_name
),
ranked_products AS (
    SELECT
        category_name,
        product_id,
        product_name,
        total_revenue,
        ROW_NUMBER() OVER (
            PARTITION BY category_name
            ORDER BY total_revenue DESC
        ) AS product_rank
    FROM product_revenue
)
SELECT
    category_name,
    product_id,
    product_name,
    ROUND(total_revenue, 2) AS total_revenue,
    product_rank
FROM ranked_products
WHERE product_rank <= 5
ORDER BY category_name, product_rank;


/* =======================================================
   QUESTION 3:
   What is each customer's lifetime value, and which
   tier (Gold, Silver, Bronze) are they in?

   Technique: CTE + NTILE()
   ======================================================= */

WITH customer_lifetime_value AS (
    SELECT
        c.customer_id,
        c.full_name,
        COALESCE(SUM(f.net_amount), 0) AS lifetime_value
    FROM analytics.dim_customers c
    LEFT JOIN analytics.fact_order_items f
        ON c.customer_key = f.customer_key
    GROUP BY
        c.customer_id,
        c.full_name
),
customer_tiers AS (
    SELECT
        customer_id,
        full_name,
        lifetime_value,
        NTILE(3) OVER (
            ORDER BY lifetime_value DESC
        ) AS tier_rank
    FROM customer_lifetime_value
)
SELECT
    customer_id,
    full_name,
    ROUND(lifetime_value, 2) AS lifetime_value,
    CASE tier_rank
        WHEN 1 THEN 'Gold'
        WHEN 2 THEN 'Silver'
        WHEN 3 THEN 'Bronze'
    END AS customer_tier
FROM customer_tiers
ORDER BY lifetime_value DESC;


/* =======================================================
   QUESTION 4:
   What is the payment success rate by payment method?

   Technique: Conditional aggregation
   ======================================================= */

SELECT
    payment_method,
    COUNT(*) AS total_payments,
    COUNT(*) FILTER (
        WHERE LOWER(TRIM(payment_status)) = 'successful'
    ) AS successful_payments,
    COUNT(*) FILTER (
        WHERE LOWER(TRIM(payment_status)) <> 'successful'
           OR payment_status IS NULL
    ) AS unsuccessful_payments,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE LOWER(TRIM(payment_status)) = 'successful'
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS success_rate_percentage
FROM analytics.fact_payments
GROUP BY payment_method
ORDER BY success_rate_percentage DESC;


/* =======================================================
   QUESTION 5:
   How many customers are new versus returning each month?

   Definition:
   New customers = customers whose first order occurs
   in that month.

   Returning customers = customers who ordered in that
   month but whose first order occurred earlier.

   Technique: MIN() + CTE + conditional aggregation
   ======================================================= */

WITH customer_first_order AS (
    SELECT
        customer_id,
        DATE_TRUNC('month', MIN(order_date))::DATE
            AS first_order_month
    FROM analytics.fact_order_items
    GROUP BY customer_id
),
monthly_customer_activity AS (
    SELECT DISTINCT
        customer_id,
        DATE_TRUNC('month', order_date)::DATE
            AS activity_month
    FROM analytics.fact_order_items
)
SELECT
    m.activity_month,
    COUNT(*) FILTER (
        WHERE m.activity_month = f.first_order_month
    ) AS new_customers,
    COUNT(*) FILTER (
        WHERE m.activity_month > f.first_order_month
    ) AS returning_customers,
    COUNT(*) AS total_active_customers
FROM monthly_customer_activity m
INNER JOIN customer_first_order f
    ON m.customer_id = f.customer_id
GROUP BY m.activity_month
ORDER BY m.activity_month;


/*
=========================================================
END OF BUSINESS ANALYSIS QUERIES

Interpretation guide:
1. Revenue comparison identifies monthly growth or decline.
2. Product ranking identifies the strongest products
   within each category.
3. Customer lifetime value segments customers by their
   relative contribution to revenue.
4. Payment success rate compares payment reliability
   across payment methods.
5. New and returning customer counts reveal customer
   acquisition and repeat-purchase activity.

Note: Customer tiers are relative NTILE(3) groups, not
fixed monetary thresholds. Payment success is defined
here as payment_status = 'Successful'. Confirm that this
matches the actual source-system status values.
=========================================================
*/
