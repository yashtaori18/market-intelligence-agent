# src/analytics/clustering.py

import pandas as pd
import numpy as np
import plotly.express as px
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import os

CHARTS_DIR = "outputs/charts"

CLUSTER_LABELS = {
    0: 'Early-Stage Regional Startups',
    1: 'High-Growth Funded Startups',
    2: 'Metro Tech Startups',
    3: 'Emerging Sector Startups'
}

def run_clustering(df, n_clusters=4):
    os.makedirs(CHARTS_DIR, exist_ok=True)
    print("🔵 Running K-Means Clustering...")

    df = df.copy()

    # Encode categorical features for clustering
    le_sector   = LabelEncoder()
    le_region   = LabelEncoder()
    le_stage    = LabelEncoder()
    le_bucket   = LabelEncoder()

    df['sector_enc']  = le_sector.fit_transform(df['sector_category'].astype(str))
    df['region_enc']  = le_region.fit_transform(df['region'].astype(str))
    df['stage_enc']   = le_stage.fit_transform(df['stage'].astype(str))
    df['bucket_enc']  = le_bucket.fit_transform(df['funding_bucket'].astype(str))

    # Fill NaN in amount
    df['amount_clean'] = df['amount_usd'].fillna(0)

    # Feature matrix
    features = ['sector_enc', 'region_enc', 'stage_enc',
                'bucket_enc', 'amount_clean']
    X = df[features].values

    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # K-Means
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    df['cluster_id'] = kmeans.fit_predict(X_scaled)
    df['cluster_label'] = df['cluster_id'].map(CLUSTER_LABELS)

    print(f"   ✅ Clusters assigned:")
    print(df['cluster_label'].value_counts().to_string())

    # PCA → 2D for visualization
    pca = PCA(n_components=2, random_state=42)
    X_pca = pca.fit_transform(X_scaled)
    df['pca_x'] = X_pca[:, 0]
    df['pca_y'] = X_pca[:, 1]

    # Plot clusters
    fig = px.scatter(
        df, x='pca_x', y='pca_y',
        color='cluster_label',
        hover_data=['company_name', 'sector_category', 'city', 'funding_bucket'],
        title='Startup Clusters (PCA 2D Projection)',
        labels={'pca_x': 'PCA Component 1', 'pca_y': 'PCA Component 2'},
        color_discrete_sequence=px.colors.qualitative.Bold
    )
    fig.write_image(f"{CHARTS_DIR}/clusters.png")
    print(f"   ✅ clusters.png saved\n")

    return df
