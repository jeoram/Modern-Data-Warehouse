from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import os
import sys

sys.path.append('/opt/airflow/scripts')

from load_survey_data import load_survey_data


def run_survey_load():
    load_survey_data(os.getenv('SURVEY_CSV_PATH'))


with DAG(
    dag_id='stackoverflow_survey_pipeline',
    start_date=datetime(2024, 1, 1),
    schedule_interval='@daily',
    catchup=False,
    default_args={
        'retries': 1,
        'retry_delay': timedelta(minutes=5),
    },
) as dag:
    load = PythonOperator(
        task_id='load_stackoverflow_survey',
        python_callable=run_survey_load,
    )

    load
