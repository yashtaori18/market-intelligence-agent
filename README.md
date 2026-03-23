# 🚀 AI Market Intelligence Agent

An end-to-end AI-powered data analytics system analyzing **1,531 Indian startup 
funding deals (2020–2025)** — combining data engineering, machine learning, 
LLM integration, and an interactive dashboard.

## 🎯 What It Does
- Ingests 3 datasets (Kaggle + government open data)
- Cleans, merges, and engineers features across 1,531 funding records
- Runs K-Means clustering to segment startups into 4 behavioral profiles
- Uses **Groq LLM (Llama 3.3 70B)** to auto-generate analyst reports
- Powers a **natural language query engine** — ask questions in plain English
- Delivers a 5-page interactive **Streamlit dashboard**

## 📊 Dashboard Pages
| Page | Description |
|------|-------------|
| 📊 Overview | KPI cards, 5 EDA charts, Top 10 funded companies |
| 🔵 Cluster Explorer | K-Means cluster visualization + filter by cluster |
| 🔍 Company Search | Search any startup → full data + AI company brief |
| 🤖 AI Report | LLM-generated market intelligence report |
| 💬 Ask Anything | Natural language → Pandas query → live result |

## 🛠️ Tech Stack
- **Data**: Pandas, Scikit-learn (K-Means, PCA), Plotly
- **AI**: Groq API (Llama 3.3 70B), LangChain-style prompt engineering
- **Dashboard**: Streamlit
- **Deployment**: Docker + Render

## 📁 Architecture
