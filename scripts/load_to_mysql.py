# load_to_mysql.py — Load hybrid recommendations and metrics to MySQL

import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
from pathlib import Path
import os

load_dotenv()

DB_URL = (
    f"mysql+pymysql://{os.getenv('MYSQL_USER')}:{os.getenv('MYSQL_PASSWORD')}"
    f"@{os.getenv('MYSQL_HOST')}:{os.getenv('MYSQL_PORT')}/{os.getenv('MYSQL_DATABASE')}"
)

DATA_PATH = Path(__file__).parent.parent / 'data' / 'processed'

def create_database(engine):
    with engine.connect() as conn:
        conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {os.getenv('MYSQL_DATABASE')}"))
        conn.commit()
    print(f"✅ Database '{os.getenv('MYSQL_DATABASE')}' ready")

def load_table(df, table_name, engine):
    df.to_sql(table_name, con=engine, if_exists='replace', index=False)
    print(f"✅ {table_name:35s} → {len(df):>7,} rows loaded")

def main():
    print("Connecting to MySQL...")
    base_engine = create_engine(
        f"mysql+pymysql://{os.getenv('MYSQL_USER')}:{os.getenv('MYSQL_PASSWORD')}"
        f"@{os.getenv('MYSQL_HOST')}:{os.getenv('MYSQL_PORT')}"
    )
    create_database(base_engine)

    engine = create_engine(DB_URL)
    print("Loading tables...\n")

    tables = {
        'rfm_segments'            : 'rfm_segments.csv',
        'customer_features'       : 'customer_features.csv',
        'category_features'       : 'category_features.csv',
        'cf_recommendations'      : 'cf_recommendations.csv',
        'cb_recommendations'      : 'cb_recommendations.csv',
        'hybrid_recommendations'  : 'hybrid_recommendations.csv',
        'cf_metrics'              : 'cf_metrics.csv',
        'cb_metrics'              : 'cb_metrics.csv',
        'hybrid_metrics'          : 'hybrid_metrics.csv',
        'copurchase_pairs'        : 'copurchase_pairs.csv',
    }

    for table_name, filename in tables.items():
        filepath = DATA_PATH / filename
        if filepath.exists():
            df = pd.read_csv(filepath)
            load_table(df, table_name, engine)
        else:
            print(f"⚠️  {filename} not found — skipping")

    print("\n✅ All tables loaded to MySQL")
    print(f"   Database: {os.getenv('MYSQL_DATABASE')}")
    print(f"   Host:     {os.getenv('MYSQL_HOST')}")

if __name__ == '__main__':
    main()