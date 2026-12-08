# Online Retail Data Platform — Demonstration Checklist

## 1. Project Overview
- [ ] Introduce the business purpose of the platform.
- [ ] Explain the source-to-warehouse architecture.
- [ ] Describe the choice of Python for ETL development.
- [ ] Explain the role of PostgreSQL and dbt.

## 2. Source and Warehouse Architecture
- [ ] Identify the Supabase PostgreSQL source database.
- [ ] Explain the seven source tables in the `shop` schema.
- [ ] Demonstrate the local `retail_dw` warehouse.
- [ ] Show the `staging` and `analytics` schemas.
- [ ] Explain why source access is read-only.

## 3. Python ETL Implementation
- [ ] Show the project configuration and environment files.
- [ ] Explain the database connection modules.
- [ ] Demonstrate the extraction logic.
- [ ] Explain full-load and incremental extraction.
- [ ] Explain chunk processing for `order_items`.
- [ ] Demonstrate the loading and UPSERT logic.
- [ ] Explain watermark management.
- [ ] Show logging and retry mechanisms.

## 4. dbt Transformation
- [ ] Demonstrate the seven staging models.
- [ ] Show the customer, product, category, and date dimensions.
- [ ] Explain the fact order items model.
- [ ] Explain the fact payments model.
- [ ] Demonstrate the incremental model.
- [ ] Show the customer tier seed.
- [ ] Explain the warehouse star schema.

## 5. Testing and Data Quality
- [ ] Show the results of `dbt run`.
- [ ] Show the results of `dbt test`.
- [ ] Explain the uniqueness and not-null tests.
- [ ] Explain relationship and accepted-value tests.
- [ ] Show the warehouse validation SQL queries.
- [ ] Explain the importance of validating actual staging record counts.

## 6. Business Analysis
- [ ] Demonstrate monthly revenue analysis.
- [ ] Explain the top-five products by category query.
- [ ] Explain customer lifetime value and customer tiers.
- [ ] Demonstrate payment success rate by payment method.
- [ ] Explain new versus returning customer analysis.

## 7. Documentation and Version Control
- [ ] Show the project README.
- [ ] Show the warehouse ERD.
- [ ] Demonstrate the dbt lineage documentation.
- [ ] Show the data quality report.
- [ ] Show the ETL execution guide.
- [ ] Demonstrate the Git commit history.

## 8. Outstanding Integration Requirement
- [ ] Obtain the instructor-provided Supabase Session Pooler credentials.
- [ ] Configure the source connection securely in `.env`.
- [ ] Execute the complete Python ETL pipeline.
- [ ] Verify that all seven staging tables contain the expected records.
- [ ] Verify incremental watermark updates.
- [ ] Run dbt transformations and tests against populated source data.
- [ ] Capture evidence of successful end-to-end execution.

## 9. Closing
Summarise the platform's architecture, automation, transformation, data quality controls, and analytical capabilities.

Clearly distinguish implemented components from integration steps that remain dependent on source database access.