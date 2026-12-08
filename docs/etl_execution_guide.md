# ETL Execution Guide

## 1. Purpose

This guide describes how to configure, execute, monitor, and troubleshoot the Python-based ETL pipeline for the Online Retail Data Platform.

The pipeline extracts data from the source Supabase PostgreSQL database and loads it into the local PostgreSQL data warehouse, where the data is made available for dbt transformations.

## 2. ETL Architecture

The pipeline follows three main stages:

1. **Extract:** Connect to the source PostgreSQL database and retrieve records from the seven source tables in the `shop` schema.
2. **Load:** Transfer extracted records into corresponding tables in the warehouse `staging` schema.
3. **Transform:** Use dbt to clean, standardise, test, and transform staging data into dimensional models and analytical fact tables.

The source database is accessed using read-only credentials. All data loading and transformation operations take place in the local warehouse.

## 3. Prerequisites

Before executing the pipeline, ensure the following are available:

- Python 3.12 or a compatible version.
- PostgreSQL installed and running.
- A configured local warehouse database named `retail_dw`.
- Source database connection details supplied by the project instructor.
- Required Python packages installed from `requirements.txt`.
- The project virtual environment configured.

## 4. Environment Configuration

The pipeline uses environment variables stored in a local `.env` file.

The configuration includes:

| Variable | Description |
|---|---|
| `SOURCE_DB_HOST` | Source database session pooler host |
| `SOURCE_DB_PORT` | Source database session pooler port |
| `SOURCE_DB_NAME` | Source database name |
| `SOURCE_DB_USER` | Read-only source database username |
| `SOURCE_DB_PASSWORD` | Source database password |
| `WAREHOUSE_DB_HOST` | Local warehouse host |
| `WAREHOUSE_DB_PORT` | Local warehouse port |
| `WAREHOUSE_DB_NAME` | Warehouse database name |
| `WAREHOUSE_DB_USER` | Warehouse database username |
| `WAREHOUSE_DB_PASSWORD` | Warehouse database password |

The source connection must use the instructor-provided **Supabase Session Pooler** details and the designated read-only account.

Sensitive credentials must not be committed to GitHub. The `.env` file is excluded through `.gitignore`, while `.env.example` provides a safe configuration template.

## 5. Running the ETL Pipeline

### Step 1: Open the project directory

Open the project in VS Code:

`C:\Users\PC\retail-data-platform`

### Step 2: Activate the virtual environment

In PowerShell, execute:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

If dependencies have not already been installed, execute:

```powershell
pip install -r requirements.txt
```

### Step 4: Verify the warehouse connection

Execute:

```powershell
python -m src.db
```

Confirm that the warehouse connection succeeds before proceeding.

### Step 5: Execute the ETL pipeline

Once the source connection details have been configured and verified, execute:

```powershell
python -m src.pipeline
```

The pipeline processes the seven source tables and loads the extracted records into the warehouse staging schema.

## 6. Extraction and Loading Strategy

The pipeline uses different extraction approaches depending on the source table.

### Full extraction

The following smaller reference tables use full extraction:

- `categories`
- `products`

### Incremental extraction

The following tables use incremental extraction based on the `updated_at` timestamp:

- `customers`
- `addresses`
- `orders`
- `order_items`
- `payments`

The `order_items` table is processed in chunks to support more manageable data transfer.

### Idempotent loading

The loading process uses PostgreSQL `INSERT ... ON CONFLICT` logic to update existing records or insert new records based on their primary keys.

This approach supports repeatable pipeline execution without creating duplicate records for existing primary keys.

## 7. Watermark Management

The pipeline stores extraction progress in:

`staging.etl_watermarks`

Watermarks track the last successful extraction timestamp for incremental tables.

The pipeline uses the stored watermark to determine which records should be retrieved during subsequent executions.

Full-load reference tables are re-extracted regardless of their stored watermark.

## 8. Logging and Error Handling

The pipeline includes logging and retry mechanisms to support monitoring and recovery.

Log output is written to:

`logs/etl_pipeline.log`

The logging process records relevant execution information, including pipeline activity, processing progress, and errors.

The retry mechanism allows temporary database or connection failures to be retried, using up to three attempts by default.

## 9. Data Transformation

After successful extraction and loading, dbt is used to transform warehouse staging tables into analytical models.

Execute the following commands from the project root:

```powershell
cd dbt_project
dbt run
dbt test
```

The transformation layer includes staging models, customer and product dimensions, a date dimension, and fact tables.

## 10. Validation and Monitoring

After execution, validate the pipeline by checking:

1. Whether the execution completed without errors.
2. Whether records were loaded into the seven staging tables.
3. Whether primary-key conflicts were handled correctly.
4. Whether incremental watermarks were updated.
5. Whether the dbt models completed successfully.
6. Whether the dbt tests passed.

A successful dbt run against empty staging tables does not confirm that source data has been extracted. Source record counts must also be verified.

## 11. Troubleshooting

| Issue | Recommended action |
|---|---|
| Source connection failure | Verify the instructor-provided Session Pooler host, port, username, password, and SSL settings. |
| Warehouse connection failure | Confirm that PostgreSQL is running and `retail_dw` exists. |
| Missing environment variables | Check the local `.env` file. |
| Python module errors | Confirm that the virtual environment is active and dependencies are installed. |
| Pipeline extraction errors | Review `logs/etl_pipeline.log` and verify source permissions. |
| Empty staging tables | Confirm that source credentials are configured and the pipeline has executed successfully. |
| dbt test failures | Review the failed test output and investigate the affected model or source data. |

## 12. Security Considerations

- Source database access must remain read-only.
- Source credentials must not be shared publicly.
- The `.env` file must not be committed to version control.
- Database passwords must not be embedded in Python scripts.
- All warehouse writes must target the local warehouse database.

## 13. Current Implementation Status

The project includes the Python ETL components, warehouse staging structures, watermark management, logging, retry handling, dbt transformation models, seed data, and data quality tests.

**Source extraction remains dependent on receiving and configuring the instructor-provided Supabase Session Pooler connection details.** Successful extraction and populated staging tables must be verified before the end-to-end pipeline can be considered complete.