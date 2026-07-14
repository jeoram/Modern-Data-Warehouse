import os
import csv
import psycopg2
from pathlib import Path


def load_survey_data(csv_path: str | None = None):
    csv_path = csv_path or os.getenv(
        'SURVEY_CSV_PATH',
        r'c:/Users/jeora/Downloads/Stack Overflow Annual Developer Survey 2024/survey_results_public.csv',
    )

    conn = psycopg2.connect(
        host=os.getenv('POSTGRES_HOST', 'localhost'),
        port=os.getenv('POSTGRES_PORT', '5432'),
        dbname=os.getenv('POSTGRES_DB', 'warehouse'),
        user=os.getenv('POSTGRES_USER', 'postgres'),
        password=os.getenv('POSTGRES_PASSWORD', 'postgres')
    )
    cur = conn.cursor()

    cur.execute('CREATE SCHEMA IF NOT EXISTS raw')
    cur.execute('CREATE SCHEMA IF NOT EXISTS analytics')

    cur.execute('''
        CREATE TABLE IF NOT EXISTS raw.stackoverflow_survey (
            response_id integer,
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
            country text,
            raw_json text
        )
    ''')

    cur.execute('TRUNCATE TABLE raw.stackoverflow_survey')

    with open(csv_path, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            cur.execute(
                '''
                INSERT INTO raw.stackoverflow_survey (
                    response_id, main_branch, age, employment, remote_work, check_value,
                    coding_activities, ed_level, learn_code, learn_code_online, tech_doc,
                    years_code, years_code_pro, dev_type, org_size, purchase_influence,
                    buy_new_tool, build_vs_buy, tech_endorse, country, raw_json
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ''',
                (
                    int(row['ResponseId']) if row.get('ResponseId') else None,
                    row.get('MainBranch'),
                    row.get('Age'),
                    row.get('Employment'),
                    row.get('RemoteWork'),
                    row.get('Check'),
                    row.get('CodingActivities'),
                    row.get('EdLevel'),
                    row.get('LearnCode'),
                    row.get('LearnCodeOnline'),
                    row.get('TechDoc'),
                    row.get('YearsCode'),
                    row.get('YearsCodePro'),
                    row.get('DevType'),
                    row.get('OrgSize'),
                    row.get('PurchaseInfluence'),
                    row.get('BuyNewTool'),
                    row.get('BuildvsBuy'),
                    row.get('TechEndorse'),
                    row.get('Country'),
                    str(row),
                ),
            )

    conn.commit()
    cur.close()
    conn.close()
    print('Stack Overflow survey data loaded into PostgreSQL')


if __name__ == '__main__':
    load_survey_data()
