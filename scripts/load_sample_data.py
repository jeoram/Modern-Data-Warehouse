import os
import psycopg2
from datetime import date


def load_sample_data():
    conn = psycopg2.connect(
        host=os.getenv('POSTGRES_HOST', 'localhost'),
        port=os.getenv('POSTGRES_PORT', '5432'),
        dbname=os.getenv('POSTGRES_DB', 'warehouse'),
        user=os.getenv('POSTGRES_USER', 'postgres'),
        password=os.getenv('POSTGRES_PASSWORD', 'postgres')
    )

    cur = conn.cursor()

    sample_data = {
        'customers': [
            (1, 'Alice', 'North'),
            (2, 'Bob', 'South'),
            (3, 'Charlie', 'West')
        ],
        'products': [
            (1, 'Laptop', 'Electronics'),
            (2, 'Mouse', 'Accessories'),
            (3, 'Desk', 'Furniture')
        ],
        'orders': [
            (101, 1, date(2024, 1, 10), 1, 2, 1200.00),
            (102, 2, date(2024, 1, 11), 2, 5, 250.00),
            (103, 3, date(2024, 1, 12), 3, 1, 300.00),
        ]
    }

    for table, rows in sample_data.items():
        cur.execute(f'TRUNCATE TABLE raw.{table} CASCADE')
        if table == 'customers':
            cur.executemany('INSERT INTO raw.customers VALUES (%s, %s, %s)', rows)
        elif table == 'products':
            cur.executemany('INSERT INTO raw.products VALUES (%s, %s, %s)', rows)
        elif table == 'orders':
            cur.executemany('INSERT INTO raw.orders VALUES (%s, %s, %s, %s, %s, %s)', rows)

    conn.commit()
    cur.close()
    conn.close()
    print('Sample data loaded into PostgreSQL')


if __name__ == '__main__':
    load_sample_data()
