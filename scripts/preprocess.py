import pandas as pd
import os
import numpy as np
from database_connection import get_engine
from sklearn.preprocessing import StandardScaler

def preprocess_data():
   
    engine = get_engine()
    df = pd.read_sql("SELECT * FROM bearing_vibration", engine)
    
    print("perimery shape :", df.shape)
    
   
    os.makedirs('../processed_data', exist_ok=True)
    

    y = df['label']
    X = df.drop(['label'], axis=1, errors='ignore')
    

    numeric_features = X.select_dtypes(include=[np.number]).columns
    scaler = StandardScaler()
    
    X_scaled = X.copy()
    X_scaled[numeric_features] = scaler.fit_transform(X[numeric_features])
    
    print("Done ")
    print(f"number of scaled parameter : {len(numeric_features)}")
    

    X_scaled.to_csv('../processed_data/X_preprocessed.csv', index=False)
    y.to_csv('../processed_data/y_labels.csv', index=False)
    
    print("   - ../processed_data/X_preprocessed.csv")
    print("   - ../processed_data/y_labels.csv")
    
    return X_scaled, y


if __name__ == "__main__":
    preprocess_data()