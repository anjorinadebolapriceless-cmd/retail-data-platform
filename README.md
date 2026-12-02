# Online Retail Data Platform

## Project Overview

The Online Retail Data Platform is an end-to-end data engineering project designed to build a reliable data pipeline for extracting, loading, transforming, and preparing online retail data for analytical use.

The platform uses Python for data ingestion, PostgreSQL for the source and data warehouse environments, and dbt for data transformation and modelling.

The project focuses on implementing structured data engineering practices, including full and incremental data loading, data quality validation, transformation workflows, and analytical data modelling.

## Technology Stack

- **Programming Language:** Python
- **Databases:** PostgreSQL
- **Data Transformation:** dbt
- **Data Ingestion:** Python
- **Version Control:** Git and GitHub

## Project Architecture

The platform follows a structured data pipeline:

1. **Source Database:** Retail data is stored in a PostgreSQL source database.
2. **Data Extraction and Ingestion:** Python extracts data from the source database.
3. **Data Warehouse:** Extracted data is loaded into a separate PostgreSQL data warehouse.
4. **Staging and Transformation:** dbt prepares and transforms the ingested data.
5. **Analytics Layer:** Transformed data is organised into analytical models using a dimensional modelling approach.
6. **SQL Analysis:** SQL queries are used to answer business and operational questions.

The source database remains read-only. All data loading and transformation activities are performed within the designated warehouse environment.

## Project Objectives

The key objectives of this project are to:

- Establish a Python-based data ingestion pipeline.
- Implement full and incremental data loading.
- Maintain data consistency and prevent duplicate records.
- Apply chunk-based loading for large datasets.
- Build a structured PostgreSQL data warehouse.
- Use dbt to transform source data into analytical models.
- Implement data quality checks and validation tests.
- Develop SQL queries to answer business questions.
- Document the pipeline, data models, and project workflow.

## Project Structure

```text
retail-data-platform/
│
├── dbt_project/
│   ├── models/
│   │   ├── staging/
│   │   └── marts/
│   ├── seeds/
│   └── tests/
│
├── docs/
├── logs/
├── sql/
├── src/
├── tests/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md

## Database Environments

The project uses two separate PostgreSQL environments:

### 1. Source Database
- Contains the original online retail data.
- Access is strictly read-only.
- Used only for data extraction.

### 2. Data Warehouse
- A separate PostgreSQL database managed for this project.
- Receives extracted data from the source database.
- Used for staging, transformation, and analytical modelling.

## Security and Configuration

Database connection details and credentials are stored in a local `.env` file.

The `.env` file is excluded from version control through `.gitignore` to prevent sensitive credentials from being committed to GitHub.

The `.env.example` file provides a template of the required environment variables without exposing actual credentials.

## Project Status

**Status:** Initial project setup completed; pipeline development in progress.

The development process will cover:

- [x] Project directory and folder structure
- [x] Python virtual environment setup
- [x] Git initialisation
- [x] Python dependency installation
- [x] Initial project documentation
- [ ] Source PostgreSQL connection
- [ ] Warehouse database configuration
- [ ] Python data ingestion pipeline
- [ ] Full and incremental loading
- [ ] dbt transformations and dimensional modelling
- [ ] Data quality testing
- [ ] SQL analytical queries
- [ ] Final documentation and project demonstration