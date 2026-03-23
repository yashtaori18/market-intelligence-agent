# src/processing/save.py

import os

PROCESSED_PATH = "data/processed/master_clean.csv"

def save_master(df):
    os.makedirs("data/processed", exist_ok=True)
    df.to_csv(PROCESSED_PATH, index=False)
    print(f"\n💾 Master CSV saved → {PROCESSED_PATH}")
    print(f"   Final shape: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"   Columns: {list(df.columns)}")
