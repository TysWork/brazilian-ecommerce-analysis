import pandas as pd
import MySQLdb
import MySQLdb.cursors
from pathlib import Path

EXPORTS = {
    "01_kpi_overview.sql": [
        "kpi_overview.csv"
    ],
    "02_revenue_trends.sql": [
        "revenue_trends.csv"
    ],
    "03_category_performance.sql": [
        "category_performance.csv"
    ],
    "04_delivery_reviews.sql": [
        "delivery_reviews.csv"
    ],
    "05_payment_behavior.sql": [
        "payment_behavior.csv",
        "credit_card_installments.csv"
    ],
    "06_seller_performance.sql": [
        "seller_performance.csv",
        "seller_reviews.csv"
    ],
    "07_geographic_sales.sql": [
        "customer_geography.csv",
        "top_customer_cities.csv"
    ]
}

BASE_DIR = Path(__file__).resolve().parent.parent
ANALYSIS_DIR = BASE_DIR / "analysis"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

DB_CONFIG = {
    "user": "olist_user",
    "password": "password",
    "host": "localhost",
    "port": 3306,
    "database": "olist_ecommerce"
}


conn = MySQLdb.connect(**DB_CONFIG)
cursor = conn.cursor()

for sql_file, csv_files in EXPORTS.items():
    sql = Path(ANALYSIS_DIR / sql_file).read_text()
    
    queries = [
        query.strip()
        for query in sql.split(";")
        if query.strip()
    ]

    if len(queries) != len(csv_files):
           raise ValueError(f"Query count mismatch in {sql_file}")
           
    for query, csv_file in zip(queries, csv_files):
        cursor.execute(query)
        columns = [col[0] for col in cursor.description]
        rows = cursor.fetchall()

        df = pd.DataFrame(rows, columns=columns)
        df.to_csv(PROCESSED_DIR / csv_file, index=False)
print(f"files added to {PROCESSED_DIR}")
cursor.close()
conn.close()