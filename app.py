# app.py

import streamlit as st
import pandas as pd
import json
import os
import random
from datetime import date
from src.ai.nl_query_engine import run_nl_query
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# ── Page config ─────────────────────────────────────────────
st.set_page_config(
    page_title="Market Intelligence Agent",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ───────────────────────────────────────────────
st.markdown("""
<style>
    .stApp { background-color: #0f1117; }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1d2e 0%, #0f1117 100%);
        border-right: 1px solid #2d2f3e;
    }
    .kpi-card {
        background: linear-gradient(135deg, #1e2130 0%, #252840 100%);
        border: 1px solid #3d3f52; border-radius: 12px;
        padding: 20px 24px; text-align: center; transition: transform 0.2s;
    }
    .kpi-card:hover { transform: translateY(-2px); }
    .kpi-value { font-size: 2rem; font-weight: 700; color: #7c83f5; margin: 0; }
    .kpi-label { font-size: 0.85rem; color: #8b8fa8; margin-top: 4px;
                 text-transform: uppercase; letter-spacing: 0.05em; }
    .section-header { font-size: 1.1rem; font-weight: 600; color: #c5c8e8;
                      padding: 8px 0; border-bottom: 2px solid #7c83f5; margin-bottom: 16px; }
    .company-card {
        background: linear-gradient(135deg, #1e2130 0%, #252840 100%);
        border: 1px solid #3d3f52; border-radius: 12px;
        padding: 20px; margin-bottom: 12px;
    }
    .company-name { font-size: 1.4rem; font-weight: 700; color: #7c83f5; }
    .company-badge {
        display: inline-block; background: #2d3050; color: #a0a4c8;
        border-radius: 20px; padding: 3px 12px; font-size: 0.8rem;
        margin: 4px 4px 4px 0; border: 1px solid #3d3f52;
    }
    .ai-report {
        background: linear-gradient(135deg, #1a1d2e 0%, #1e2130 100%);
        border: 1px solid #3d3f52; border-left: 4px solid #7c83f5;
        border-radius: 8px; padding: 24px; line-height: 1.8;
    }
    .stTextInput input {
        background: #1e2130 !important; border: 1px solid #3d3f52 !important;
        border-radius: 8px !important; color: #c5c8e8 !important;
    }
    .stButton button {
        background: linear-gradient(135deg, #7c83f5, #5c63d8) !important;
        color: white !important; border: none !important;
        border-radius: 8px !important; font-weight: 600 !important;
        padding: 8px 20px !important; transition: opacity 0.2s !important;
    }
    .stButton button:hover { opacity: 0.85 !important; }
    [data-testid="stMetric"] {
        background: #1e2130; border: 1px solid #3d3f52;
        border-radius: 10px; padding: 16px !important;
    }
    [data-testid="stMetricValue"] { color: #7c83f5 !important; }
    [data-testid="stMetricLabel"] { color: #8b8fa8 !important; }
    [data-testid="stDataFrame"] { border-radius: 8px; overflow: hidden; }
    h1 { color: #e0e2f0 !important; }
    h2 { color: #c5c8e8 !important; }
    h3 { color: #a0a4c8 !important; }
</style>
""", unsafe_allow_html=True)

# ── Load data ────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("data/processed/master_clean.csv")
    with open("outputs/analytics_summary.json") as f:
        summary = json.load(f)
    with open("outputs/insight_report.md") as f:
        report = f.read()
    return df, summary, report

df, summary, report = load_data()

# ── Session state ────────────────────────────────────────────
if 'query_history' not in st.session_state:
    st.session_state.query_history = []

# ── Sidebar ──────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 20px 0 10px'>
        <div style='font-size:2.5rem'>🚀</div>
        <div style='font-size:1.2rem; font-weight:700; color:#e0e2f0'>Market Intelligence</div>
        <div style='font-size:0.8rem; color:#8b8fa8; margin-top:4px'>Indian Startup Ecosystem</div>
        <div style='font-size:0.75rem; color:#5c5f7a'>2020 – 2025</div>
    </div>
    <hr style='border-color:#2d2f3e; margin:10px 0'>
    """, unsafe_allow_html=True)

    page = st.radio(
        "",
        ["📊 Overview", "🔵 Cluster Explorer",
         "🔍 Company Search", "🤖 AI Report", "💬 Ask Anything"],
        label_visibility="collapsed"
    )

    st.markdown("<hr style='border-color:#2d2f3e; margin:16px 0'>", unsafe_allow_html=True)
    st.markdown(f"""
    <div style='font-size:0.78rem; color:#5c5f7a; padding:0 8px'>
        📦 {summary['total_deals']:,} deals analysed<br>
        🏙️ Across {df['city'].nunique()} cities<br>
        🗂️ {df['sector_category'].nunique()} sector categories
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<hr style='border-color:#2d2f3e; margin:16px 0'>", unsafe_allow_html=True)

    # ── Quick Win 2: Data freshness badge ──
    st.markdown(f"""
    <div style='text-align:center; font-size:0.72rem; color:#3d3f52; padding:0 16px'>
        🔄 Last updated<br>
        <span style='color:#5c5f7a'>{date.today().strftime('%d %b %Y')}</span>
    </div>
    """, unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════
# PAGE 1 — OVERVIEW
# ════════════════════════════════════════════════════════════
if page == "📊 Overview":
    st.markdown("# 📊 Indian Startup Market Overview")
    st.markdown("<p style='color:#8b8fa8'>Analysis of funding deals across India · 2020–2025</p>", unsafe_allow_html=True)
    st.markdown("---")

    # KPI row
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Deals",      f"{summary['total_deals']:,}")
    c2.metric("Total Funding",    f"${summary['total_funding_usd']/1e9:.1f}B")
    c3.metric("Avg Deal Size",    f"${summary['avg_deal_size_usd']/1e6:.1f}M")
    c4.metric("Median Deal Size", f"${summary['median_deal_size_usd']/1e6:.1f}M")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Quick Win 4: Random Insight Button ──
    col_insight, _ = st.columns([2, 3])
    with col_insight:
        if st.button("🎲 Surprise Me — Random Insight"):
            insights = [
                f"🏙️ **{df['city'].value_counts().index[0]}** leads with **{df['city'].value_counts().iloc[0]}** deals — more than any other city.",
                f"📂 **{df['sector_category'].value_counts().index[0]}** is the most active sector with **{df['sector_category'].value_counts().iloc[0]}** deals.",
                f"💰 The largest single deal in this dataset was **${df['amount_usd'].max()/1e6:.1f}M**.",
                f"🗺️ **{df['region'].value_counts().index[0]}** India dominates with **{df['region'].value_counts().iloc[0]}** deals ({df['region'].value_counts().iloc[0]*100//len(df)}% of all deals).",
                f"📈 **{df['stage'].value_counts().index[0]}** is the most common funding stage with **{df['stage'].value_counts().iloc[0]}** deals.",
                f"🔵 The biggest cluster is **{df['cluster_label'].value_counts().index[0]}** with **{df['cluster_label'].value_counts().iloc[0]}** startups.",
                f"💡 Only **{df['amount_usd'].notna().sum()}** out of **{len(df)}** deals disclosed their funding amount.",
                f"🏆 **{df.nlargest(1,'amount_usd')['company_name'].values[0]}** raised the most at **${df['amount_usd'].max()/1e6:.1f}M**.",
            ]
            st.markdown(f"""
            <div style='background:linear-gradient(135deg,#1e2130,#252840);
                        border:1px solid #7c83f5; border-radius:10px;
                        padding:18px 20px; color:#e0e2f0; font-size:1rem;
                        line-height:1.6; margin-top:8px'>
                {random.choice(insights)}
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-header'>Top Sectors by Deal Count</div>", unsafe_allow_html=True)
        st.image("outputs/charts/top_sectors.png", use_container_width=True)
    with col2:
        st.markdown("<div class='section-header'>Regional Distribution</div>", unsafe_allow_html=True)
        st.image("outputs/charts/region_distribution.png", use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-header'>Funding Stages</div>", unsafe_allow_html=True)
        st.image("outputs/charts/funding_stages.png", use_container_width=True)
    with col2:
        st.markdown("<div class='section-header'>Funding Size Buckets</div>", unsafe_allow_html=True)
        st.image("outputs/charts/funding_buckets.png", use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-header'>Top 10 Cities</div>", unsafe_allow_html=True)
        st.image("outputs/charts/top_cities.png", use_container_width=True)
    with col2:
        st.markdown("<div class='section-header'>Data Explorer</div>", unsafe_allow_html=True)
        st.dataframe(
            df[['company_name','sector_category','city','stage','funding_bucket','region']].head(20),
            use_container_width=True,
            hide_index=True
        )

    # ── Quick Win 1: Top 10 Most Funded ──
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='section-header'>🏆 Top 10 Most Funded Companies</div>", unsafe_allow_html=True)
    top_funded = (
        df[df['amount_usd'].notna()]
        .sort_values('amount_usd', ascending=False)
        [['company_name','sector_category','city','amount_usd','stage','funding_bucket']]
        .head(10)
        .reset_index(drop=True)
    )
    top_funded.index += 1
    top_funded['amount_usd'] = top_funded['amount_usd'].apply(lambda x: f"${x/1e6:.1f}M")
    top_funded.columns = ['Company','Sector','City','Amount','Stage','Bucket']
    st.dataframe(top_funded, use_container_width=True)


# ════════════════════════════════════════════════════════════
# PAGE 2 — CLUSTER EXPLORER
# ════════════════════════════════════════════════════════════
elif page == "🔵 Cluster Explorer":
    st.markdown("# 🔵 Startup Cluster Explorer")
    st.markdown("<p style='color:#8b8fa8'>K-Means clustering across sector, stage, region and funding size</p>", unsafe_allow_html=True)
    st.markdown("---")

    st.image("outputs/charts/clusters.png", use_container_width=True)
    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("### Cluster Profiles")
    cols = st.columns(len(summary['cluster_profiles']))
    for i, cluster in enumerate(summary['cluster_profiles']):
        with cols[i]:
            avg = cluster['avg_amount']
            avg_str = f"${avg/1e6:.1f}M" if avg and avg > 0 else "N/A"
            st.markdown(f"""
            <div class='company-card' style='text-align:center'>
                <div style='font-size:0.85rem; color:#7c83f5; font-weight:600'>
                    {cluster['cluster_label']}
                </div>
                <div style='font-size:1.6rem; font-weight:700; color:#e0e2f0; margin:8px 0'>
                    {int(cluster['count'])}
                </div>
                <div style='font-size:0.75rem; color:#8b8fa8'>startups</div>
                <hr style='border-color:#2d2f3e; margin:10px 0'>
                <div class='company-badge'>📂 {cluster['top_sector']}</div>
                <div class='company-badge'>📍 {cluster['top_region']}</div>
                <div class='company-badge'>💰 Avg {avg_str}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### Filter by Cluster")

    if 'cluster_label' in df.columns:
        selected = st.selectbox("Select cluster:", df['cluster_label'].dropna().unique())
        filtered = df[df['cluster_label'] == selected][[
            'company_name','sector_category','city','funding_bucket','stage','region'
        ]]
        st.dataframe(filtered, use_container_width=True, hide_index=True)
        st.caption(f"{len(filtered)} startups in this cluster")
    else:
        st.warning("⚠️ cluster_label not found. Re-run `python3 pipeline.py` to regenerate master CSV.")


# ════════════════════════════════════════════════════════════
# PAGE 3 — COMPANY SEARCH
# ════════════════════════════════════════════════════════════
elif page == "🔍 Company Search":
    st.markdown("# 🔍 Company Intelligence Search")
    st.markdown("<p style='color:#8b8fa8'>Search any startup — get full data + AI-generated company overview</p>", unsafe_allow_html=True)
    st.markdown("---")

    search = st.text_input("Search company name:", placeholder="e.g. Swiggy, Razorpay, Ola...")

    if search:
        results = df[df['company_name'].str.contains(search, case=False, na=False)]

        if results.empty:
            st.markdown(f"""
            <div style='background:#1e2130; border:1px solid #3d3f52; border-radius:10px;
                        padding:24px; text-align:center; color:#8b8fa8'>
                😕 No company found matching "<b>{search}</b>".<br>
                <span style='font-size:0.85rem'>Try a partial name like "Swi" for Swiggy</span>
            </div>
            """, unsafe_allow_html=True)
        else:
            if len(results) > 1:
                selected_name = st.selectbox(
                    f"Found {len(results)} matches — select one:",
                    results['company_name'].unique()
                )
                company = results[results['company_name'] == selected_name].iloc[0]
            else:
                company = results.iloc[0]

            st.markdown(f"""
            <div class='company-card'>
                <div class='company-name'>{company['company_name']}</div>
                <div style='margin:10px 0'>
                    <span class='company-badge'>📂 {company['sector_category']}</span>
                    <span class='company-badge'>📍 {company['city']}</span>
                    <span class='company-badge'>🗺️ {company['region']}</span>
                    <span class='company-badge'>📈 {company['stage']}</span>
                    <span class='company-badge'>💰 {company['funding_bucket']}</span>
                    <span class='company-badge'>🔵 {company.get('cluster_label','N/A')}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**Funding Details**")
                amount = company['amount_usd']
                amount_str = f"${amount/1e6:.2f}M" if pd.notna(amount) and amount > 0 else "Undisclosed"
                for k, v in {
                    "Amount": amount_str,
                    "Stage": company['stage'],
                    "Bucket": company['funding_bucket'],
                    "Source": company['source'],
                    "Date": str(company['date']) if pd.notna(company['date']) else "N/A"
                }.items():
                    st.markdown(f"<div style='display:flex;justify-content:space-between;padding:6px 0;border-bottom:1px solid #2d2f3e'><span style='color:#8b8fa8'>{k}</span><span style='color:#e0e2f0;font-weight:500'>{v}</span></div>", unsafe_allow_html=True)

            with col2:
                st.markdown("**Company Details**")
                investors_str = str(company['investors'])
                for k, v in {
                    "Sector": company['sector'],
                    "Category": company['sector_category'],
                    "City": company['city'],
                    "Region": company['region'],
                    "Investors": investors_str[:60] + "..." if len(investors_str) > 60 else investors_str,
                    "Cluster": company.get('cluster_label','N/A')
                }.items():
                    st.markdown(f"<div style='display:flex;justify-content:space-between;padding:6px 0;border-bottom:1px solid #2d2f3e'><span style='color:#8b8fa8'>{k}</span><span style='color:#e0e2f0;font-weight:500'>{v}</span></div>", unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("### 🤖 AI Company Overview")

            if st.button("Generate AI Overview"):
                with st.spinner("Generating company intelligence..."):
                    groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
                    amount = company['amount_usd']
                    amount_str = f"${amount/1e6:.2f}M" if pd.notna(amount) and amount > 0 else "Undisclosed"

                    prompt = f"""
                    Based on the following Indian startup data, write a concise company intelligence brief:

                    Company: {company['company_name']}
                    Sector: {company['sector']} ({company['sector_category']})
                    Location: {company['city']}, {company['region']} India
                    Funding Stage: {company['stage']}
                    Funding Amount: {amount_str}
                    Investors: {company['investors']}
                    Cluster: {company.get('cluster_label','N/A')}

                    Write in this structure:
                    **What they do**: 1-2 sentence description based on sector/vertical
                    **Market position**: What their funding stage suggests about growth stage
                    **Investor signal**: What the funding bucket and stage says about investor confidence
                    **Cluster context**: What it means to belong to '{company.get('cluster_label','N/A')}'
                    **Watch out for**: 1 key risk for this type of startup

                    Keep under 200 words. Be specific and insightful.
                    """

                    response = groq_client.chat.completions.create(
                        model="llama-3.3-70b-versatile",
                        messages=[
                            {"role": "system", "content": "You are a sharp startup analyst."},
                            {"role": "user",   "content": prompt}
                        ],
                        temperature=0.5,
                        max_tokens=400
                    )
                    ai_overview = response.choices[0].message.content
                    st.markdown(f"""
                    <div class='ai-report'>
                        {ai_overview.replace(chr(10), '<br>')}
                    </div>
                    """, unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════
# PAGE 4 — AI REPORT
# ════════════════════════════════════════════════════════════
elif page == "🤖 AI Report":
    st.markdown("# 🤖 AI Market Intelligence Report")
    st.markdown("<p style='color:#8b8fa8'>Generated by Llama 3.3 70B · Powered by real Indian startup funding data</p>", unsafe_allow_html=True)
    st.markdown("---")

    st.markdown(f"<div class='ai-report'>{report.replace(chr(10), '<br>')}</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Quick Win 5: Download + Regenerate ──
    col1, col2 = st.columns([1, 3])
    with col1:
        st.download_button(
            label="📥 Download Report",
            data=report,
            file_name=f"market_intelligence_report_{date.today().strftime('%Y%m%d')}.md",
            mime="text/markdown"
        )
    with col2:
        if st.button("🔄 Regenerate Report"):
            with st.spinner("Generating fresh insights..."):
                from src.ai.insight_generator import generate_insight_report, load_summary
                generate_insight_report(load_summary())
                st.success("✅ Report regenerated! Refresh the page to see it.")


# ════════════════════════════════════════════════════════════
# PAGE 5 — ASK ANYTHING   ← FIXED: now inside elif block
# ════════════════════════════════════════════════════════════
elif page == "💬 Ask Anything":
    st.markdown("# 💬 Ask Anything About the Data")
    st.markdown("<p style='color:#8b8fa8'>Plain English → Pandas query → Live result</p>", unsafe_allow_html=True)
    st.markdown("---")

    # ── Quick Win 3: Search History ──
    if st.session_state.query_history:
        st.markdown("<div class='section-header'>🕐 Recent Queries</div>", unsafe_allow_html=True)
        for past_q in st.session_state.query_history:
            st.markdown(f"""
            <div style='background:#1e2130; border:1px solid #2d2f3e; border-radius:8px;
                        padding:9px 14px; margin:4px 0; font-size:0.83rem; color:#8b8fa8'>
                🔍 {past_q}
            </div>
            """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("**Try these:**")
    examples = [
        "Which city has the most funded startups?",
        "How many Fintech deals were in the South region?",
        "What is the average funding for Series A startups?",
        "Which sector has the highest average deal size?"
    ]
    cols = st.columns(2)
    for i, ex in enumerate(examples):
        cols[i % 2].markdown(f"""
        <div style='background:#1e2130; border:1px solid #3d3f52; border-radius:8px;
                    padding:10px 14px; margin:4px 0; font-size:0.85rem; color:#a0a4c8'>
            💡 {ex}
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    question = st.text_input("Your question:", placeholder="e.g. Which sector has the most deals?")

    if st.button("🔍 Run Query"):
        if not question:
            st.warning("Please enter a question first.")
        else:
            with st.spinner("Thinking..."):
                result, code = run_nl_query(question)

            # Save to history
            if question not in st.session_state.query_history:
                st.session_state.query_history.insert(0, question)
                st.session_state.query_history = st.session_state.query_history[:5]

            st.markdown("**Generated Pandas Code:**")
            st.code(code, language="python")
            st.markdown("**Result:**")

            if isinstance(result, str):
                if "Error" in result:
                    st.markdown(f"""
                    <div style='background:#2a1a1a; border:1px solid #7c3333; border-radius:8px;
                                padding:16px; color:#e07c7c; font-size:0.9rem'>
                        ⚠️ {result}
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div style='background:#1e2130; border:1px solid #3d3f52; border-radius:8px;
                                padding:16px; color:#7c83f5; font-size:1.4rem;
                                font-weight:700; text-align:center'>
                        {result}
                    </div>
                    """, unsafe_allow_html=True)
            elif hasattr(result, 'to_frame'):
                st.dataframe(result.to_frame(), use_container_width=True, hide_index=False)
            elif hasattr(result, 'columns'):
                st.dataframe(result, use_container_width=True, hide_index=True)
            else:
                st.markdown(f"""
                <div style='background:#1e2130; border:1px solid #3d3f52; border-radius:8px;
                            padding:16px; color:#7c83f5; font-size:1.4rem;
                            font-weight:700; text-align:center'>
                    {result}
                </div>
                """, unsafe_allow_html=True)
