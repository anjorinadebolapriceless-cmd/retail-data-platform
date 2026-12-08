
# Data Quality Report – Online Retail Data Platform

## 1. Purpose

This document describes the data quality controls implemented in the Online Retail Data Platform. The controls are designed to improve data reliability, consistency and accuracy throughout the warehouse transformation process.

## 2. Data Quality Testing Framework

Data quality validation is implemented using dbt tests.

The following test categories are applied:

| Test | Purpose |
|---|---|
| not_null | Ensures critical fields do not contain NULL values |
| unique | Ensures primary and business key fields contain unique values |
| relationships | Validates referential integrity between fact and dimension tables |
| accepted_values | Ensures fields contain only permitted values |

## 3. Tested Analytical Models

The tests cover the following models:

- dim_customers
- dim_products
- dim_categories
- dim_date
- fact_order_items

## 4. Test Execution Results

The initial dbt test execution returned:

**29 tests passed.**

The complete dbt project was also executed successfully.

These results confirm that the configured tests passed against the warehouse data available at the time of execution.

## 5. Data Quality Controls

The platform incorporates the following controls:

1. Primary key validation through uniqueness tests.
2. Mandatory field validation through not-null tests.
3. Referential integrity checks between fact and dimension models.
4. Controlled values validation through accepted-values tests.
5. Incremental processing to support ongoing data updates.
6. Upsert logic in the Python ingestion process to prevent duplicate records during repeated loads.
7. Logging and retry mechanisms to support error monitoring and recovery.

## 6. Limitations and Validation Status

The successful dbt test results demonstrate that the configured tests execute and pass against the data currently available in the warehouse.

Full source-data validation remains dependent on successfully connecting to the instructor-provided Supabase source database and completing the initial extraction.

After source extraction, all dbt models and tests must be executed again to validate the actual loaded records.

## 7. Ongoing Monitoring

The following activities are recommended for ongoing data quality management:

- Review ETL logs after each pipeline execution.
- Monitor extraction and loading failures.
- Re-run dbt tests after data updates.
- Investigate uniqueness, nullability and relationship test failures.
- Review incremental loading and watermark behaviour.
- Maintain documentation of identified issues and corrective actions.

## 8. Conclusion

The platform includes a structured data quality framework combining Python ingestion controls and dbt validation tests.

The framework provides a foundation for reliable data extraction, transformation and analytical reporting.
