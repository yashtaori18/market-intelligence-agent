# src/ingestion/kaggle_loader.py

import pandas as pd
import os

RAW_PATH = "data/raw/startup_funding_raw.csv"

def load_kaggle_data():
    if not os.path.exists(RAW_PATH):
        raise FileNotFoundError(
            f"❌ File not found: {RAW_PATH}\n"
            "📥 Download from: https://www.kaggle.com/datasets/"
            "vagdevititikshag/indian-startup-funding-dataset-20202025\n"
            "💾 Save as: data/raw/startup_funding_raw.csv"
        )

    df = pd.read_csv(RAW_PATH)

    print(f"✅ [Loader 1] Kaggle Funding 2020-2025")
    print(f"   Rows: {df.shape[0]} | Columns: {df.shape[1]}")
    print(f"   Columns: {list(df.columns)}\n")

    return df

if __name__ == "__main__":
    df = load_kaggle_data()
    print(df.head(3))
