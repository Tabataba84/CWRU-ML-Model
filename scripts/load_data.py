import pandas as pd
from database_connection import get_engine

def load_data(table_name='bearing_vibration', limit=None):
    """import from MySQL"""
    engine = get_engine()
    
    query = f"SELECT * FROM {table_name}"
    if limit:
        query += f" LIMIT {limit}"
    
    df = pd.read_sql(query, engine)
    
    print(f"done | shape: {df.shape}")
    return df

if __name__ == "__main__":
    df = load_data()
    print(df[['label', 'load', 'rms', 'peak_freq']].head())