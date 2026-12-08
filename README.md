# Online Retail Data Platform

## Project Overview

The **Online Retail Data Platform** is an end-to-end data engineering project designed to establish a reliable and scalable data pipeline for extracting, loading, transforming, and preparing online retail data for analytical consumption.

The platform uses Python for data ingestion and pipeline orchestration, PostgreSQL as the database and data warehouse technology, and dbt for data transformation, testing, and dimensional modelling.

The project implements structured data engineering practices, including full and incremental data extraction, idempotent loading, watermark management, chunk-based processing, automated logging, retry mechanisms, data quality testing, and analytical data modelling.

The solution is designed to support reliable data integration and provide a structured foundation for business intelligence and analytical reporting.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.12 |
| Database | PostgreSQL |
| Data Ingestion | Python, SQLAlchemy, Pandas |
| Data Transformation | dbt |
| Database Connectivity | psycopg2 |
| Data Modelling | Dimensional Modelling |
| Query Language | SQL |
| Version Control | Git and GitHub |
| Development Environment | Visual Studio Code |

## Project Architecture

The platform follows a structured data engineering architecture:

1. **Source Database:** Supabase PostgreSQL provides the original online retail data through a read-only learner account.
2. **Data Extraction:** Python connects to the source database and extracts data from the designated retail tables.
3. **Data Loading:** Extracted records are loaded into the PostgreSQL data warehouse using controlled loading mechanisms.
4. **Staging Layer:** Raw source records are organised into staging models using dbt.
5. **Transformation Layer:** dbt transforms and organises data into dimension and fact models.
6. **Analytics Layer:** Dimensional models provide structured data for analytical queries and business reporting.
7. **Business Analysis:** SQL queries address revenue performance, product performance, customer lifetime value, payment success rates, and customer acquisition and retention.

The source database is treated as read-only. All data loading and transformation activities take place within the designated warehouse environment.

## Key Project Objectives

- Develop a Python-based data ingestion pipeline.
- Implement full and incremental data extraction.
- Maintain data consistency through idempotent loading.
- Apply chunk-based processing for large datasets.
- Implement watermark management for incremental extraction.
- Introduce retry mechanisms and automated pipeline logging.
- Build a structured PostgreSQL data warehouse.
- Transform source data using dbt.
- Implement dimensional modelling through fact and dimension tables.
- Apply automated data quality tests.
- Develop SQL queries to answer business and operational questions.
- Document the architecture, data models, and pipeline workflow.

## Data Warehouse Design

The warehouse is organised around a staging layer and an analytical layer.

### Staging Models

The seven source tables are represented by the following staging models:

- `stg_categories`
- `stg_customers`
- `stg_addresses`
- `stg_products`
- `stg_orders`
- `stg_order_items`
- `stg_payments`

### Dimension Models

- `dim_customers`
- `dim_products`
- `dim_categories`
- `dim_date`

### Fact Models

- `fact_order_items`
- `fact_payments`

The principal order-item fact table follows a grain of one record per order item. It includes calculated gross amount, discount amount, and net amount to support revenue and product performance analysis.

## Python ETL Pipeline

The Python ingestion components are organised into separate modules to support maintainability and clear separation of responsibilities.

Key capabilities implemented include:

- Database connection and environment configuration.
- Source data extraction.
- Warehouse data loading.
- UPSERT-based loading to support idempotency.
- Incremental extraction using update timestamps.
- Watermark retrieval and persistence.
- Chunk-based processing for order item records.
- Automated logging.
- Retry handling for recoverable failures.
- Pipeline orchestration.

**Execution status:** The ETL components have been developed and tested locally. Full extraction and end-to-end pipeline validation remain pending access to the instructor-provided Supabase Session Pooler credentials.

## Data Quality and Testing

Data quality is incorporated into the transformation workflow through dbt tests.

Implemented validation checks include:

- Not-null tests.
- Uniqueness tests.
- Referential integrity tests.
- Accepted-value tests.

The project has successfully completed 29 dbt tests across the initial warehouse models, with an additional five tests successfully executed for the payment fact model.

The data quality documentation is available in `docs/data_quality.md`.

## Business Analysis

Five SQL analytical queries have been developed to address key retail business questions:

1. **Monthly Revenue Performance:** Monthly revenue analysis and comparison with the previous month using Common Table Expressions and the `LAG()` window function.
2. **Top Products by Category:** Ranking the top five products within each product category.
3. **Customer Lifetime Value:** Calculating customer lifetime value and assigning customer tiers.
4. **Payment Performance:** Evaluating payment success rates by payment method.
5. **Customer Acquisition and Retention:** Comparing new and returning customers across reporting months.

The queries are documented in `sql/analysis_queries.sql`.

Execution against populated warehouse data is pending completion of source data extraction.

## Project Structure

```text
retail-data-platform/
│
├── dbt_project/
│   ├── models/
│   │   ├── staging/
│   │   └── marts/
│   ├── macros/
│   ├── seeds/
│   ├── tests/
│   └── dbt_project.yml
│
├── docs/
│   ├── warehouse_erd.md
│   ├── data_quality.md
│   └── dbt_lineage.png
│
├── logs/
│
├── sql/
│   ├── warehouse_ddl.sql
│   ├── etl_metadata_ddl.sql
│   └── analysis_queries.sql
│
├── src/
│   ├── config.py
│   ├── db.py
│   ├── extract.py
│   ├── load.py
│   ├── logger.py
│   ├── pipeline.py
│   ├── retry.py
│   └── watermark.py
│
├── tests/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Database Environments

The project uses two separate PostgreSQL environments.

### 1. Source Database

- Hosted on Supabase PostgreSQL.
- Contains the original online retail data.
- Access is restricted to the read-only learner account.
- Used exclusively for data extraction.

### 2. Data Warehouse

- Hosted locally using PostgreSQL.
- Database name: `retail_dw`.
- Contains the staging and analytical schemas.
- Used for data loading, transformation, and analytical modelling.

## Security and Configuration

Database connection details and credentials are stored in a local `.env` file.

The `.env` file is excluded from version control through `.gitignore` to prevent sensitive credentials from being committed to GitHub.

The `.env.example` file provides a template of the required environment variables without exposing actual credentials.

The source database connection is designed to use the Supabase Session Pooler and a read-only learner account.

## Documentation and Evidence

Project documentation and technical evidence are maintained in the `docs/` directory.

- `warehouse_erd.md` — Warehouse entity relationship diagram and modelling decisions.
- `data_quality.md` — Data quality controls and test results.
- `dbt_lineage.png` — Screenshot of the dbt model lineage graph.

## Current Project Status

**Development status:** Core infrastructure, ETL components, dbt transformations, and analytical SQL development completed. Source integration and end-to-end validation remain outstanding.

| Project Component | Status |
|---|---|
| Project structure and environment setup | Completed |
| Git version control | Completed |
| PostgreSQL warehouse creation | Completed |
| Staging table definitions | Completed |
| ETL metadata and watermark table | Completed |
| Python ETL component development | Completed |
| Python component testing | Completed |
| dbt staging models | Completed |
| dbt dimension models | Completed |
| dbt fact models | Completed |
| dbt seed configuration | Completed |
| dbt automated testing | Completed |
| SQL business analysis queries | Developed; execution pending data |
| Warehouse ERD and data quality documentation | Completed |
| dbt documentation and lineage evidence | Completed |
| Supabase source connection | Pending credentials |
| Full source data extraction | Pending |
| End-to-end pipeline validation | Pending |
| Final populated-data analysis and demonstration | Pending |

## Future Work

The remaining implementation activities are:

- Obtain the instructor-provided Supabase Session Pooler connection details.
- Establish and validate the read-only source database connection.
- Execute the Python ETL pipeline against the source data.
- Validate full and incremental extraction.
- Verify warehouse record counts and data consistency.
- Execute analytical SQL queries against populated data.
- Complete end-to-end testing and pipeline recovery validation.
- Finalise the project demonstration.

---

**Project:** Online Retail Data Platform  
**Focus:** Data Engineering | Python | PostgreSQL | dbt | SQL

## Final Project Validation

The Online Retail Data Platform was successfully implemented and validated.

| Component | Result |
|---|---:|
| Source tables extracted | 7 |
| Records loaded into staging | 7,565 |
| dbt models built | 13 |
| dbt tests passed | 34 |
| Duplicate primary keys | 0 |
| Business analysis queries | 5 |

### Technology Stack
- Python – ETL pipeline
- PostgreSQL – Data warehouse
- SQL – Data validation and business analysis
- dbt – Data transformation and testing
- Git and GitHub – Version control