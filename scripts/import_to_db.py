import os
import pandas as pd
from sqlalchemy import create_engine
import urllib.parse

# ===================== setting =====================

script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
CSV_PATH = os.path.join(project_root, 'cwru_features_final.csv')

print(f"Looking for CSV at: {CSV_PATH}")

# ===================== MySQL Configuration =====================
MYSQL_CONFIG = {
    'user': 'root',
    'password': 'At.12345678',     
    'host': 'localhost',
    'database': 'cwru'
}

password_encoded = urllib.parse.quote_plus(MYSQL_CONFIG['password'])
connection_string = f"mysql+pymysql://{MYSQL_CONFIG['user']}:{password_encoded}@{MYSQL_CONFIG['host']}/{MYSQL_CONFIG['database']}?charset=utf8mb4"

# ========================================
if not os.path.exists(CSV_PATH):
    print(f"❌ ERROR: File not found: {CSV_PATH}")
    print("Please make sure 'cwru_features_final.csv' exists in the project root folder.")
    exit(1)

print("Reading CSV file...")
df = pd.read_csv(CSV_PATH)

print(f"CSV loaded successfully | Rows: {len(df):,} | Columns: {len(df.columns)}")

print("Connecting to MySQL...")
engine = create_engine(connection_string)

table_name = 'bearing_vibration'

print(f"Importing data to table '{table_name}'...")
df.to_sql(name=table_name, con=engine, if_exists='replace', index=False, chunksize=1000)

print(f"✅ Data successfully imported to table '{table_name}'")
print(f"Total rows: {len(df):,}")

print("\nSample data:")
print(df[['label', 'load', 'rms', 'peak_freq']].head(3))