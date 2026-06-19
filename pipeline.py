"""
Main Pipeline for CWRU Bearing Fault Diagnosis Project
"""

import subprocess
import os

def run_pipeline():
    print("="*80)
    print("STARTING CWRU Bearing Fault Diagnosis Pipeline")
    print("="*80)
    
    steps = [
        ("Import Data to Database", "scripts/import_to_db.py"),
        ("Database Connection Test", "scripts/database_connection.py"),
        ("Load Data", "scripts/load_data.py"),
        ("Preprocessing", "scripts/preprocess.py"),
        ("Feature Engineering", "scripts/feature_engineering.py")
    ]
    
    for step_name, script_path in steps:
        print(f"\nRUNNING: {step_name}")
        print("-" * 60)
        
        try:
            result = subprocess.run(["python", script_path], 
                                  check=True)
            
            print(f"✅ {step_name} completed successfully!\n")
            
        except subprocess.CalledProcessError as e:
            print(f"❌ ERROR in {step_name}!")
            print("Pipeline stopped.")
            return False
        except FileNotFoundError:
            print(f"❌ File not found: {script_path}")
            return False
    
    print("="*80)
    print("FULL PIPELINE EXECUTED SUCCESSFULLY!")
    print("All steps completed. Final data is in './final_data/' folder")
    print("="*80)
    return True


if __name__ == "__main__":
    run_pipeline()