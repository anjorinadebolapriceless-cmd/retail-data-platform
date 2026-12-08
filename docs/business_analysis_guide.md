# Business Analysis Guide

## Online Retail Data Platform

### 1. Purpose

This document explains the five business questions addressed by the analytical SQL queries in `sql/analysis_queries.sql`.

The queries use the analytical warehouse models to provide insights into revenue performance, product performance, customer value, payment efficiency, and customer acquisition and retention.

### 2. Monthly Revenue and Previous-Month Comparison

**Business question:** How does revenue change from month to month?

**Analytical approach:**
- Aggregate net sales by month.
- Use a Common Table Expression (CTE) to organise the monthly results.
- Apply the `LAG()` window function to retrieve the previous month's revenue.

**Business value:** Helps management monitor revenue trends, identify changes in sales performance, and compare monthly results.

### 3. Top Five Products by Revenue Within Each Category

**Business question:** Which five products generate the highest revenue within each product category?

**Analytical approach:**
- Join the order-item fact table with product and category dimensions.
- Calculate product revenue.
- Use `ROW_NUMBER()` with partitioning by category to rank products.
- Return the top five products in each category.

**Business value:** Supports product performance evaluation, merchandising decisions, and inventory planning.

### 4. Customer Lifetime Value and Customer Segmentation

**Business question:** What is the total revenue contribution of each customer, and how can customers be grouped by value?

**Analytical approach:**
- Aggregate net sales by customer.
- Apply the `NTILE()` window function to divide customers into three value groups.
- Use a `CASE` expression to assign Gold, Silver, and Bronze tiers.

**Business value:** Helps identify high-value customers and supports customer retention and targeted marketing strategies.

### 5. Payment Success Rate by Payment Method

**Business question:** Which payment methods have the highest successful payment rates?

**Analytical approach:**
- Group payment records by payment method.
- Count successful payments and total payment attempts.
- Calculate the success rate as a percentage.

**Business value:** Helps identify payment methods that perform well and highlights potential payment processing issues.

### 6. New Versus Returning Customers by Month

**Business question:** How many customers are making their first purchase compared with customers who have purchased previously?

**Analytical approach:**
- Identify each customer's first order month.
- Aggregate distinct active customers by month.
- Separate new customers from returning customers using conditional aggregation.

**Business value:** Helps management understand customer acquisition and retention patterns over time.

### 7. Analytical Techniques Applied

| SQL technique | Application |
|---|---|
| Common Table Expressions (CTEs) | Organising multi-step analytical queries |
| Aggregate functions | Calculating revenue and transaction metrics |
| `LAG()` | Comparing current and previous monthly revenue |
| `ROW_NUMBER()` | Ranking products within categories |
| `NTILE()` | Segmenting customers by value |
| `CASE` | Assigning customer tiers |
| Conditional aggregation | Calculating payment and customer metrics |
| Table joins | Combining facts and dimensions |

### 8. Interpretation and Validation

The analytical queries are designed to operate on the transformed warehouse models.

Business conclusions should only be drawn after:
- The source data has been successfully extracted.
- The staging tables have been populated.
- The dbt models have been executed successfully.
- Data quality tests have passed.
- The analytical queries have returned validated results.

**Important:** Query definitions demonstrate the analytical approach, but actual business findings must be based on executed results. No revenue, customer, or payment performance conclusions should be assumed before the source data is available.