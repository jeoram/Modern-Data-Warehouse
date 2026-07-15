#!/bin/bash
set -euo pipefail

until python - <<'PY'
import socket
import sys

try:
    sock = socket.create_connection(("postgres", 5432), timeout=2)
    sock.close()
    sys.exit(0)
except Exception:
    sys.exit(1)
PY
do
  sleep 2
done

python - <<'PY'
import psycopg2

conn = psycopg2.connect(host="postgres", port=5432, user="postgres", password="postgres", dbname="postgres")
conn.autocommit = True
cur = conn.cursor()
cur.execute("SELECT 1 FROM pg_database WHERE datname='airflow'")
if cur.fetchone() is None:
    cur.execute("CREATE DATABASE airflow")
cur.close()
conn.close()
PY

case "${1:-run}" in
  init)
    airflow db migrate
    if ! airflow users list | grep -q '^admin'; then
      airflow users create --username admin --firstname Airflow --lastname Admin --role Admin --email admin@example.com --password admin
    fi
    ;;
  webserver)
    exec airflow webserver
    ;;
  scheduler)
    exec airflow scheduler
    ;;
  *)
    exec "$@"
    ;;
esac
