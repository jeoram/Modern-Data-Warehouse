from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import os
import sys

sys.path.append('/opt/airflow/scripts')

from load_sample_data import load_sample_data


def load_sample_data_wrapper():
    load_sample_data()


with DAG(
    dag_id='modern_data_warehouse_dag',
    start_date=datetime(2024, 1, 1),
    schedule_interval='@daily',
    catchup=False,
    default_args={
        'retries': 1,
        'retry_delay': timedelta(minutes=5),
    },
) as dag:
    ingest = PythonOperator(
        task_id='load_sample_data',
        python_callable=load_sample_data_wrapper,
    )

    ingest
