# pipeline.py

from src.ingestion.kaggle_loader import load_kaggle_data
from src.ingestion.funding_2024_loader import load_funding_2024
from src.ingestion.startups_loader import load_startups_data

from src.processing.cleaner import clean_funding_2020, clean_funding_2024, clean_startups
from src.processing.merger import merge_datasets
from src.processing.feature_engineer import add_features
from src.processing.save import save_master

from src.analytics.eda import run_eda
from src.analytics.clustering import run_clustering
from src.analytics.aggregator import build_summary

from src.ai.insight_generator import generate_insight_report, load_summary

def run_pipeline():
    print("\n🚀 Starting Market Intelligence Pipeline...")
    print("=" * 50)

    # --- LAYER 1: INGESTION ---
    print("\n📥 LAYER 1: Data Ingestion\n")
    funding_df   = load_kaggle_data()
    funding_2024 = load_funding_2024()
    startups_df  = load_startups_data()

    # --- LAYER 2: PROCESSING ---
    print("\n🔧 LAYER 2: Data Processing\n")
    clean_f1 = clean_funding_2020(funding_df)
    clean_f2 = clean_funding_2024(funding_2024)
    clean_s  = clean_startups(startups_df)
    master   = merge_datasets(clean_f1, clean_f2, clean_s)
    master   = add_features(master)

    # --- LAYER 3: ANALYTICS ---
    print("\n📊 LAYER 3: Analytics Engine\n")
    run_eda(master)
    master  = run_clustering(master)   # adds cluster_label column
    save_master(master)                # ← MOVED HERE: now saves with cluster_label
    summary = build_summary(master)

    # --- LAYER 4: AI INSIGHT ENGINE ---
    print("\n🤖 LAYER 4: AI Insight Engine\n")
    generate_insight_report(summary)

    print("=" * 50)
    print("✅ All 4 Layers Complete!\n")
    print("   📁 outputs/charts/              → 6 PNG charts")
    print("   📄 outputs/analytics_summary.json → data summary")
    print("   📝 outputs/insight_report.md      → AI report")

    return master

if __name__ == "__main__":
    run_pipeline()
