import pandas as pd
import numpy as np
import os
from sklearn.preprocessing import LabelEncoder

def feature_engineering():
    """
    Perform advanced feature engineering on the preprocessed dataset.
    """
    X = pd.read_csv('../processed_data/X_preprocessed.csv')
    y = pd.read_csv('../processed_data/y_labels.csv')['label']
    
    print("Shape before Feature Engineering:", X.shape)
    
    os.makedirs('../final_data', exist_ok=True)
    
    # ===================== Feature Engineering =====================
    
    # 1. Load related features 
    if 'load' in X.columns:
        X['load'] = pd.to_numeric(X['load'], errors='coerce')
        X['load_squared'] = X['load'] ** 2
        
        X['load_category'] = pd.cut(X['load'], 
                                   bins=[-0.5, 0.5, 1.5, 2.5, 3.5], 
                                   labels=['0HP', '1HP', '2HP', '3HP'])
    
    # 2. Ratio features
    if 'rms' in X.columns and 'max_abs' in X.columns:
        X['crest_factor'] = X['max_abs'] / (X['rms'] + 1e-8)
    
    if 'peak_freq' in X.columns and 'spectral_centroid' in X.columns:
        X['freq_ratio'] = X['peak_freq'] / (X['spectral_centroid'] + 1e-8)
    
    # 3. Power spectrum features
    power_cols = [col for col in X.columns if col.startswith('power_band_')]
    if power_cols:
        X['total_power'] = X[power_cols].sum(axis=1)
        X['power_variance'] = X[power_cols].var(axis=1)
        X['dominant_band_ratio'] = X[power_cols].max(axis=1) / (X['total_power'] + 1e-8)
    
    # 4. Remove unnecessary columns
    columns_to_drop = ['filename', 'folder', 'segment_start']
    for col in columns_to_drop:
        if col in X.columns:
            X = X.drop(columns=col)
    
    # 5. One-Hot Encoding
    if 'load_category' in X.columns:
        X = pd.get_dummies(X, columns=['load_category'], prefix='load_cat', drop_first=True)
    
    # 6. Encode target
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)
    
    # Save label mapping
    label_mapping = dict(zip(le.classes_, le.transform(le.classes_)))
    pd.Series(label_mapping).to_csv('../final_data/label_mapping.csv')
    
    # ===================== Save final data =====================
    X.to_csv('../final_data/X_final.csv', index=False)
    pd.DataFrame({'label': y, 'label_encoded': y_encoded}).to_csv('../final_data/y_final.csv', index=False)
    
    print("\n✅ Feature Engineering completed successfully!")
    print(f"Final feature shape: {X.shape}")
    print(f"Number of classes: {len(le.classes_)}")
    print("\nFinal columns:")
    print(X.columns.tolist())
    
    return X, y_encoded, le.classes_


if __name__ == "__main__":
    feature_engineering()