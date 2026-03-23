# src/ingestion/startups_loader.py

import pandas as pd
import os

RAW_PATH = "data/raw/startups_india_raw.csv"

def load_startups_data():
    if not os.path.exists(RAW_PATH):
        raise FileNotFoundError(
            f"❌ Not found: {RAW_PATH}\n"
            "Download from: https://www.kaggle.com/datasets/anshtanwar/list-of-startups"
        )

    df = pd.read_csv(RAW_PATH, low_memory=False, encoding='latin-1')

    print(f"✅ Startups India dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"   Columns: {list(df.columns)}\n")
    return df

if __name__ == "__main__":
    df = load_startups_data()
    print(df.head(3))
