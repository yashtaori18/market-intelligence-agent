# src/analytics/aggregator.py

import pandas as pd
import json
import os

OUTPUT_PATH = "outputs/analytics_summary.json"

def build_summary(df):
    os.makedirs("outputs", exist_ok=True)
    print("📦 Building analytics summary JSON...")

    summary = {}

    # 1. Overall stats
    summary['total_deals']           = int(len(df))
    summary['total_funding_usd']     = float(df['amount_usd'].sum())
    summary['avg_deal_size_usd']     = float(df['amount_usd'].mean())
    summary['median_deal_size_usd']  = float(df['amount_usd'].median())

    # 2. Top 5 sectors by deal count
    summary['top_sectors'] = (
        df['sector_category']
        .value_counts()
        .head(5)
        .to_dict()
    )

    # 3. Region breakdown
    summary['region_distribution'] = (
        df['region']
        .value_counts()
        .to_dict()
    )

    # 4. Funding stage breakdown
    summary['stage_breakdown'] = (
        df['stage']
        .value_counts()
        .head(8)
        .to_dict()
    )

    # 5. Funding bucket breakdown
    summary['funding_buckets'] = (
        df['funding_bucket']
        .value_counts()
        .to_dict()
    )

    # 6. Top 5 cities
    summary['top_cities'] = (
        df['city']
        .value_counts()
        .head(5)
        .to_dict()
    )

    # 7. Cluster profiles
    cluster_profiles = (
        df.groupby('cluster_label')
        .agg(
            count=('company_name', 'count'),
            avg_amount=('amount_usd', 'mean'),
            top_sector=('sector_category', lambda x: x.value_counts().index[0]),
            top_region=('region', lambda x: x.value_counts().index[0])
        )
        .round(2)
        .reset_index()
        .to_dict(orient='records')
    )
    summary['cluster_profiles'] = cluster_profiles

    # Save as JSON
    with open(OUTPUT_PATH, 'w') as f:
        json.dump(summary, f, indent=2)

    print(f"✅ Analytics summary saved → {OUTPUT_PATH}\n")
    return summary
