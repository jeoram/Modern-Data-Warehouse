"""Fast bulk loader using PostgreSQL COPY command - much faster than row-by-row inserts."""
import os
import psycopg2

CSV_PATH = os.getenv('SURVEY_CSV_PATH', '/tmp/survey.csv')

conn = psycopg2.connect(
    host=os.getenv('POSTGRES_HOST', 'localhost'),
    port=os.getenv('POSTGRES_PORT', '5432'),
    dbname=os.getenv('POSTGRES_DB', 'warehouse'),
    user=os.getenv('POSTGRES_USER', 'postgres'),
    password=os.getenv('POSTGRES_PASSWORD', 'postgres'),
)
cur = conn.cursor()

cur.execute('CREATE SCHEMA IF NOT EXISTS raw')
cur.execute('CREATE SCHEMA IF NOT EXISTS analytics')

cur.execute('''
    DROP TABLE IF EXISTS raw.stackoverflow_survey;
    CREATE TABLE raw.stackoverflow_survey (
        response_id text,
        main_branch text,
        age text,
        employment text,
        remote_work text,
        check_value text,
        coding_activities text,
        ed_level text,
        learn_code text,
        learn_code_online text,
        tech_doc text,
        years_code text,
        years_code_pro text,
        dev_type text,
        org_size text,
        purchase_influence text,
        buy_new_tool text,
        build_vs_buy text,
        tech_endorse text,
        country text
    )
''')

print(f"Loading CSV from {CSV_PATH} using COPY...")
with open(CSV_PATH, 'r', encoding='utf-8') as f:
    # skip header
    next(f)
    cur.copy_expert(
        """COPY raw.stackoverflow_survey (
            response_id, main_branch, age, employment, remote_work, check_value,
            coding_activities, ed_level, learn_code, learn_code_online, tech_doc,
            years_code, years_code_pro, dev_type, org_size, purchase_influence,
            buy_new_tool, build_vs_buy, tech_endorse, country
        ) FROM STDIN WITH (FORMAT CSV, NULL '')""",
        f
    )

conn.commit()
cur.execute('SELECT COUNT(*) FROM raw.stackoverflow_survey')
count = cur.fetchone()[0]
print(f"SUCCESS: {count} rows loaded into raw.stackoverflow_survey")
cur.close()
conn.close()
