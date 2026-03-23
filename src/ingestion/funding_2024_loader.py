# src/ingestion/funding_2024_loader.py

import pandas as pd
import os

RAW_PATH = "data/raw/startup_funding_2024.csv"

def load_funding_2024():
    if not os.path.exists(RAW_PATH):
        raise FileNotFoundError(
            f"❌ Not found: {RAW_PATH}\n"
            "Download from: https://www.kaggle.com/datasets/aniketdash7/indian-startup-funding-data-2024"
        )

    df = pd.read_csv(RAW_PATH)
    print(f"✅ 2024 Funding dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"   Columns: {list(df.columns)}\n")
    return df

if __name__ == "__main__":
    df = load_funding_2024()
    print(df.head(3))
