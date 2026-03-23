# src/analytics/eda.py

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

CHARTS_DIR = "outputs/charts"

def run_eda(df):
    os.makedirs(CHARTS_DIR, exist_ok=True)
    print("📊 Running EDA...")

    # 1. Top 10 sectors by deal count
    sector_counts = (
        df['sector_category']
        .value_counts()
        .head(10)
        .reset_index()
    )
    sector_counts.columns = ['sector_category', 'deal_count']

    fig1 = px.bar(
        sector_counts,
        x='deal_count', y='sector_category',
        orientation='h',
        title='Top Sectors by Deal Count',
        color='deal_count',
        color_continuous_scale='Blues',
        labels={'deal_count': 'Number of Deals', 'sector_category': 'Sector'}
    )
    fig1.update_layout(yaxis={'categoryorder': 'total ascending'})
    fig1.write_image(f"{CHARTS_DIR}/top_sectors.png")
    print("   ✅ top_sectors.png saved")

    # 2. Region distribution — pie chart
    region_counts = df['region'].value_counts().reset_index()
    region_counts.columns = ['region', 'count']

    fig2 = px.pie(
        region_counts,
        names='region', values='count',
        title='Deal Distribution by Region',
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    fig2.write_image(f"{CHARTS_DIR}/region_distribution.png")
    print("   ✅ region_distribution.png saved")

    # 3. Funding stage breakdown
    stage_counts = df['stage'].value_counts().head(10).reset_index()
    stage_counts.columns = ['stage', 'count']

    fig3 = px.bar(
        stage_counts,
        x='stage', y='count',
        title='Top 10 Funding Stages',
        color='count',
        color_continuous_scale='Greens',
        labels={'count': 'Number of Deals', 'stage': 'Funding Stage'}
    )
    fig3.update_layout(xaxis_tickangle=-35)
    fig3.write_image(f"{CHARTS_DIR}/funding_stages.png")
    print("   ✅ funding_stages.png saved")

    # 4. Funding bucket distribution
    bucket_order = [
        'Pre-Seed (<$1M)', 'Seed ($1M–$10M)',
        'Series A ($10M–$50M)', 'Series B ($50M–$200M)',
        'Growth Stage (>$200M)', 'Unknown'
    ]
    bucket_counts = (
        df['funding_bucket']
        .value_counts()
        .reindex(bucket_order, fill_value=0)
        .reset_index()
    )
    bucket_counts.columns = ['funding_bucket', 'count']

    fig4 = px.bar(
        bucket_counts,
        x='funding_bucket', y='count',
        title='Deals by Funding Size Bucket',
        color='count',
        color_continuous_scale='Oranges',
        labels={'count': 'Number of Deals', 'funding_bucket': 'Bucket'}
    )
    fig4.update_layout(xaxis_tickangle=-20)
    fig4.write_image(f"{CHARTS_DIR}/funding_buckets.png")
    print("   ✅ funding_buckets.png saved")

    # 5. Top 10 cities
    city_counts = df['city'].value_counts().head(10).reset_index()
    city_counts.columns = ['city', 'count']

    fig5 = px.bar(
        city_counts,
        x='city', y='count',
        title='Top 10 Cities by Deal Count',
        color='count',
        color_continuous_scale='Purples',
        labels={'count': 'Number of Deals', 'city': 'City'}
    )
    fig5.write_image(f"{CHARTS_DIR}/top_cities.png")
    print("   ✅ top_cities.png saved")

    print(f"\n✅ EDA complete — 5 charts saved to {CHARTS_DIR}/\n")
