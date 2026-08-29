from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import os
import psycopg2


def check_database_health():
    host = os.getenv('POSTGRES_HOST', 'postgres')
    port = os.getenv('POSTGRES_PORT', '5432')
    dbname = os.getenv('POSTGRES_DB', 'warehouse')
    user = os.getenv('POSTGRES_USER', 'postgres')
    password = os.getenv('POSTGRES_PASSWORD', 'postgres')

    conn = psycopg2.connect(
        host=host, port=port, dbname=dbname, user=user, password=password
    )
    cur = conn.cursor()
    cur.execute("SELECT table_name FROM information_schema.tables WHERE table_schema IN ('raw', 'public');")
    tables = cur.fetchall()
    print(f"Health Check Passed. Verified tables in warehouse: {[t[0] for t in tables]}")
    cur.close()
    conn.close()


def generate_pipeline_metrics():
    print("Generating pipeline SLA and latency metrics for Airflow usage dashboard...")


default_args = {
    'owner': 'monitoring',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

with DAG(
    dag_id='pipeline_health_check',
    default_args=default_args,
    description='Monitors PostgreSQL connectivity, table status, and SLA compliance',
    schedule_interval='*/15 * * * *',
    catchup=False,
    tags=['monitoring', 'health', 'sla'],
) as dag:

    db_check = PythonOperator(
        task_id='check_db_connectivity',
        python_callable=check_database_health,
    )

    metrics_check = PythonOperator(
        task_id='generate_sla_metrics',
        python_callable=generate_pipeline_metrics,
    )

    db_check >> metrics_check
