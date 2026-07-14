# Modern Data Warehouse

This repository now supports loading the Stack Overflow 2024 Developer Survey dataset into PostgreSQL, transforming it with dbt, and orchestrating the pipeline with Airflow.

## Architecture

- PostgreSQL: stores the raw survey data in the raw schema.
- Python: loads the CSV into PostgreSQL.
- dbt: creates analytics-ready models from the raw survey table.
- Airflow: orchestrates the ingestion workflow.
- Power BI: can connect to the analytics view for dashboards.

## Quick start

1. Start the stack:
   ```bash
   docker compose up -d
   ```
2. Load the survey data:
   ```bash
   docker compose run --rm airflow-scheduler python /opt/airflow/scripts/load_survey_data.py
   ```
3. Run dbt:
   ```bash
   docker compose run --rm airflow-scheduler dbt run --project-dir /opt/airflow/dbt --profiles-dir /opt/airflow/dbt
   ```

## Notes

The ingestion script expects the survey CSV at:
- c:/Users/jeora/Downloads/Stack Overflow Annual Developer Survey 2024/survey_results_public.csv

If you are running inside Docker, mount the file or adjust SURVEY_CSV_PATH accordingly.
