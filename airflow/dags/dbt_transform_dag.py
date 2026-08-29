from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'modern_data_warehouse',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=2),
}

with DAG(
    dag_id='dbt_transformation_pipeline',
    default_args=default_args,
    description='Orchestrates dbt models and data quality tests in PostgreSQL',
    schedule_interval='@hourly',
    catchup=False,
    tags=['dbt', 'transformation', 'warehouse'],
) as dag:

    dbt_run = BashOperator(
        task_id='dbt_run_models',
        bash_command='dbt run --project-dir /opt/airflow/dbt --profiles-dir /opt/airflow/dbt',
    )

    dbt_test = BashOperator(
        task_id='dbt_test_models',
        bash_command='dbt test --project-dir /opt/airflow/dbt --profiles-dir /opt/airflow/dbt',
    )

    dbt_run >> dbt_test
