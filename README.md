# Modern Data Warehouse

This repository demonstrates a modern data pipeline that ingests, transforms, and orchestrates data using industry-standard tools. Currently, it supports loading the Stack Overflow 2024 Developer Survey dataset into PostgreSQL, transforming it with dbt, and orchestrating the workflow with Airflow.

## 📊 Airflow Usage & Operations Dashboard

A real-time telemetry and performance dashboard for monitoring Airflow DAG executions, task performance, bottlenecks, and system health.

- **Live Interactive Dashboard**: `http://localhost:8500`
- **Standard Airflow Web UI**: `http://localhost:8081` (Credentials: `admin` / `admin`)
- **Online Preview**: [View Airflow Dashboard](https://htmlpreview.github.io/?https://github.com/jeoram/Modern-Data-Warehouse/blob/main/docs/airflow_dashboard.html)

### Key Features
- **Real-Time Operations KPIs**: Active DAGs, total runs, success rate %, average task execution duration, and scheduler heartbeat metrics.
- **Dynamic Charts (ApexCharts)**: DAG run history timelines, status distributions, and task duration bottleneck analysis.
- **DAG Execution Controls**: Trigger DAG runs directly from the interactive dashboard.
- **Enriched Pipelines**:
  - `data_pipeline_dag`: Loads sample data into PostgreSQL `raw` schema.
  - `stackoverflow_survey_pipeline`: Ingests Developer Survey dataset.
  - `dbt_transformation_pipeline`: Runs and tests dbt models.
  - `pipeline_health_check`: Periodic database connectivity and SLA latency checks.

---

## 🛠️ Architecture

- **PostgreSQL**: Serves as the core data warehouse, storing raw survey data and dbt transformed analytics models.
- **Python**: Data ingestion scripts and dashboard API server (`scripts/dashboard_server.py`).
- **dbt (data build tool)**: Handles data transformations into analytics-ready marts.
- **Airflow**: Pipeline orchestrator scheduling ingestion, dbt models, and health checks.
- **Airflow Usage Dashboard**: Real-time operational monitoring dashboard.
- **Power BI**: Interactive business intelligence reporting.

---

## 🚀 Quick Start

1. **Start the Docker stack (PostgreSQL + Airflow + Airflow Dashboard)**:
   ```bash
   docker compose up -d
   ```
   Or launch the dashboard server locally:
   ```bash
   python scripts/start_dashboard.py
   ```

2. **Access the Dashboards**:
   - Airflow Usage Dashboard: [http://localhost:8500](http://localhost:8500)
   - Airflow Web UI: [http://localhost:8081](http://localhost:8081)

3. **Load Survey Data**:
   ```bash
   docker compose run --rm airflow-scheduler python /opt/airflow/scripts/fast_load.py
   ```

4. **Run dbt Transformations**:
   ```bash
   docker compose run --rm airflow-scheduler dbt run --project-dir /opt/airflow/dbt --profiles-dir /opt/airflow/dbt
   ```

## Notes

The data ingestion script expects the survey CSV file to be located at:
- `c:/Users/jeora/Downloads/Stack Overflow Annual Developer Survey 2024/survey_results_public.csv`

If you are running the project inside Docker, ensure you mount the file properly or adjust the `SURVEY_CSV_PATH` environment variable as needed.
