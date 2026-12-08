# Data Quality Report – Online Retail Data Platform

## 1. Purpose

This document describes the data quality controls implemented in the Online Retail Data Platform. These controls are designed to improve data reliability, consistency, integrity and accuracy throughout the warehouse transformation process.

The framework combines Python-based ingestion controls with dbt testing to support reliable data processing and analytical modelling.

## 2. Data Quality Testing Framework

Data quality validation is implemented using dbt tests.

The following test categories are applied:

| Test | Purpose |
|---|---|
| not_null | Ensures critical fields do not contain NULL values |
| unique | Ensures primary and business key fields contain unique values |
| relationships | Validates referential integrity between fact and dimension tables |
| accepted_values | Ensures fields contain only permitted values |

These tests are configured within the dbt model schema definitions.

## 3. Tested Analytical Models

The dbt analytical layer includes the following models:

### Dimension Models
- dim_customers
- dim_products
- dim_categories
- dim_date

### Fact Models
- fact_order_items
- fact_payments

The staging layer contains seven models representing the original source tables.

## 4. Test Execution Results

The project has successfully completed the following validation activities:

| Validation Activity | Result |
|---|---:|
| Initial dbt test execution | 29 tests passed |
| Additional payment fact model tests | 5 tests passed |
| Latest complete dbt test execution | 34 tests passed |
| Complete dbt model execution | 13 models passed |
| Python syntax compilation | Successful |
| Python ETL component tests | Completed successfully |
| Logging test | Completed successfully |
| Retry mechanism test | Completed successfully |

The latest dbt test execution returned **34 passing tests**.

The complete dbt model execution returned **13 successful models**, comprising seven staging models, four dimension models and two fact models.

These results confirm that the configured validation tests and transformation models execute successfully against the warehouse environment available at the time of testing.

## 5. Data Quality Controls

The platform incorporates the following controls:

1. **Primary key validation:** Uniqueness tests are applied to relevant key fields.
2. **Mandatory field validation:** Not-null tests are used to identify missing values in critical fields.
3. **Referential integrity:** Relationship tests validate connections between fact and dimension models.
4. **Controlled values validation:** Accepted-values tests check configured categorical fields.
5. **Incremental processing:** Watermark-based extraction supports ongoing data updates.
6. **Idempotent loading:** PostgreSQL UPSERT operations prevent duplicate records during repeated loading operations.
7. **Chunk-based processing:** Large datasets, particularly order item records, are processed in manageable batches.
8. **Error monitoring:** Logging records pipeline activities and execution errors.
9. **Retry mechanisms:** Recoverable failures can be retried to improve pipeline reliability.

## 6. Limitations and Validation Status

The successful dbt test results demonstrate that the configured tests execute and pass against the data currently available in the warehouse.

However, the source database extraction has not yet been completed because the instructor-provided Supabase Session Pooler connection credentials are outstanding.

Consequently:

- The staging models and analytical transformations have been built successfully.
- The configured dbt tests have passed.
- Full source-data profiling and validation have not yet been completed.
- Business analysis results cannot yet be validated against actual retail transactions.

Following successful source integration, the complete ETL pipeline, dbt models and tests must be executed again against the populated warehouse.

Additional data profiling should then assess record counts, missing values, duplicate records, referential integrity and consistency between source and warehouse data.

## 7. Ongoing Monitoring

The following activities are recommended for ongoing data quality management:

- Review ETL logs after each pipeline execution.
- Monitor extraction and loading failures.
- Re-run dbt tests after data updates.
- Investigate uniqueness, nullability and relationship test failures.
- Review incremental loading and watermark behaviour.
- Compare source and warehouse record counts.
- Maintain documentation of identified issues and corrective actions.

## 8. Conclusion

The Online Retail Data Platform incorporates a structured data quality framework combining Python ingestion controls, PostgreSQL loading mechanisms and dbt validation tests.

The successful execution of 34 dbt tests and 13 transformation models demonstrates that the implemented warehouse structure and configured validation framework operate successfully in the current development environment.

Full source-data validation and end-to-end pipeline verification remain outstanding pending access to the instructor-provided Supabase database.

The framework provides a foundation for reliable data integration, transformation and analytical reporting.

---

**Project:** Online Retail Data Platform  
**Focus:** Data Engineering | Python | PostgreSQL | dbt | SQL