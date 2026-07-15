# Modern Data Warehouse

This repository demonstrates a modern data pipeline that ingests, transforms, and orchestrates data using industry-standard tools. Currently, it supports loading the Stack Overflow 2024 Developer Survey dataset into PostgreSQL, transforming it with dbt, and orchestrating the workflow with Airflow.

## Architecture

- **PostgreSQL**: Serves as the core data warehouse, storing the raw survey data in a dedicated schema.
- **Python**: Used for data ingestion and fast loading of the CSV into PostgreSQL.
- **dbt (data build tool)**: Handles data transformation by creating analytics-ready models from the raw survey tables.
- **Airflow**: Orchestrates the entire ETL pipeline, scheduling and monitoring ingestion and transformation tasks.
- **Power BI**: Connects to the structured analytics views in PostgreSQL to create interactive dashboards.

## Quick Start

1. Start the Docker stack (PostgreSQL + Airflow):
   ```bash
   docker compose up -d
   ```
2. Load the survey data into PostgreSQL:
   ```bash
   docker compose run --rm airflow-scheduler python /opt/airflow/scripts/fast_load.py
   ```
3. Run dbt models to transform the data:
   ```bash
   docker compose run --rm airflow-scheduler dbt run --project-dir /opt/airflow/dbt --profiles-dir /opt/airflow/dbt
   ```

## Notes

The data ingestion script expects the survey CSV file to be located at:
- `c:/Users/jeora/Downloads/Stack Overflow Annual Developer Survey 2024/survey_results_public.csv`

If you are running the project inside Docker, ensure you mount the file properly or adjust the `SURVEY_CSV_PATH` environment variable as needed.
