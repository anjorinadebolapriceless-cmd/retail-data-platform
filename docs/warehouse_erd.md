
# Online Retail Data Platform – Warehouse ERD

## 1. Overview

The analytical warehouse follows a dimensional modelling approach using a star schema. It consists of one central fact table, `fact_order_items`, supported by four dimension tables.

The design supports analysis of sales revenue, customer purchasing behaviour, product performance, category performance and sales trends over time.

## 2. Entity Relationship Diagram

```mermaid
erDiagram
    DIM_CUSTOMERS ||--o{ FACT_ORDER_ITEMS : "customer_key"
    DIM_PRODUCTS ||--o{ FACT_ORDER_ITEMS : "product_key"
    DIM_CATEGORIES ||--o{ FACT_ORDER_ITEMS : "category_key"
    DIM_DATE ||--o{ FACT_ORDER_ITEMS : "date_key"

    DIM_CUSTOMERS {
        varchar customer_key PK
        bigint customer_id
        varchar first_name
        varchar last_name
        varchar full_name
        varchar email
        varchar phone
        date signup_date
        boolean is_active
    }

    DIM_PRODUCTS {
        varchar product_key PK
        bigint product_id
        integer category_id
        varchar sku
        varchar product_name
        numeric unit_price
        numeric cost_price
        boolean is_active
    }

    DIM_CATEGORIES {
        varchar category_key PK
        integer category_id
        varchar category_name
        varchar description
    }

    DIM_DATE {
        varchar date_key PK
        date date_day
        integer year
        integer quarter
        integer month_number
        varchar month_name
        integer day_of_month
        integer day_of_week
        varchar day_name
        boolean is_weekend
    }

    FACT_ORDER_ITEMS {
        bigint order_item_id PK
        bigint order_id
        varchar customer_key FK
        varchar product_key FK
        varchar category_key FK
        varchar date_key FK
        integer quantity
        numeric unit_price
        numeric discount_pct
        numeric gross_amount
        numeric discount_amount
        numeric net_amount
        varchar order_status
        timestamptz order_date
        timestamptz updated_at
    }
```

## 3. Fact Table Grain

The grain of `fact_order_items` is **one row per order item**.

Each record represents an individual product line within a customer order. An order containing multiple products therefore produces multiple fact records.

This grain supports detailed analysis of product sales, quantities, discounts and net revenue.

## 4. Table Descriptions

| Table | Type | Purpose |
|---|---|---|
| dim_customers | Dimension | Stores customer descriptive attributes |
| dim_products | Dimension | Stores product information |
| dim_categories | Dimension | Stores product category information |
| dim_date | Dimension | Provides calendar attributes for time-based analysis |
| fact_order_items | Fact | Stores order-item measures and dimension keys |

## 5. Key Measures

- **Gross Amount:** Quantity × Unit Price
- **Discount Amount:** Gross Amount × Discount Percentage
- **Net Amount:** Gross Amount − Discount Amount

## 6. Design Decisions

1. A star schema was selected to simplify analytical queries and reporting.
2. The fact table uses an order-item grain to preserve transaction-level detail.
3. Dimension surrogate keys are generated using MD5 hashes of the corresponding source identifiers.
4. The fact table uses an incremental materialization strategy with `delete+insert` to support updates to existing order items.
5. A separate date dimension supports calendar-based reporting and trend analysis.
6. Customer, product, category and date dimensions provide descriptive context for fact-table measures.
