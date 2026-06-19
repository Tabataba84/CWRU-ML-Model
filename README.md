# DS_Project_P2_[Your Student Number]

## Phase 2: Bearing Fault Diagnosis using Vibration Signals (CWRU Dataset)

### Project Overview
This project focuses on **Predictive Maintenance** and fault diagnosis of electric motor bearings using the famous **Case Western Reserve University (CWRU)** bearing dataset. Vibration signals are processed in both time and frequency domains to detect different types of bearing faults.

### Project Structure
DS_Project_P2_[810102475]/
├── database/
│   └── cwru_dataset.db
├── processed_data/
│   ├── X_preprocessed.csv
│   └── y_labels.csv
├── final_data/
│   ├── X_final.csv
│   ├── y_final.csv
│   └── label_mapping.csv
├── scripts/
│   ├── import_to_db.py
│   ├── database_connection.py
│   ├── load_data.py
│   ├── preprocess.py
│   └── feature_engineering.py
├── pipeline.py
├── requirements.txt
├── cwru_feature_final.csv
└── README.md


### How to Run the Pipeline

1. Make sure **MySQL** is running and the schema `cwru` has been created.
2. Update your MySQL password in `scripts/database_connection.py` and `scripts/import_to_db.py`.
3. Run the full automated pipeline with one command:

```bash
python pipeline.py

 Pipeline Stages

Import Data to Database: Loads CSV data into MySQL
Preprocessing: Handles scaling and data cleaning
Feature Engineering: Creates advanced features
Final Data: Saves processed dataset ready for modeling

Feature Engineering Summary
Final Features (35 columns):

Time Domain Features: RMS, Mean, Std, Max Abs, Kurtosis, Skewness, Crest Factor
Frequency Domain Features (DFT): Peak Frequency, Spectral Centroid, Spectral RMS, Spectral Kurtosis, Power in multiple frequency bands
Engineered Features:
load_squared
crest_factor
freq_ratio
total_power, power_variance, dominant_band_ratio
One-hot encoded load_category


Total Samples: 13,967
Number of Classes: 29 (different combinations of fault type, location, and load)
Technologies Used

Python 3
MySQL + SQLAlchemy
Pandas, NumPy, Scikit-learn
FFT (SciPy)