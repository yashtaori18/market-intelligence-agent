# src/ai/insight_generator.py

import json
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SUMMARY_PATH = "outputs/analytics_summary.json"
REPORT_PATH  = "outputs/insight_report.md"

PROMPT_TEMPLATE = """
You are a senior market analyst specializing in the Indian startup ecosystem.
Below is a structured JSON summary of Indian startup funding data (2020–2025).

DATA SUMMARY:
{json_data}

Write a professional analyst report with EXACTLY this structure:

# Indian Startup Market Intelligence Report

## Executive Summary
2-3 sentences summarizing the overall market health and key story.

## Top 3 Macro Insights
For each insight: state the finding, back it with a specific number from the data,
and explain what it means for the market.

## Sector Analysis
Which sectors are leading, which are emerging, and which are underperforming.
Be specific with numbers.

## Regional Trends
How deal activity is distributed across North, South, West, East India.
Identify the dominant hub and any rising regions.

## Cluster Insights
Describe each startup cluster profile in 1-2 sentences — what type of startups
are in it, their typical funding size and sector.

## 2 Strategic Recommendations
One for founders, one for investors. Be specific and actionable.

Keep the total report under 500 words. Use actual numbers from the data throughout.
"""

def generate_insight_report(summary: dict) -> str:
    print("🤖 Generating AI insight report...")

    json_data = json.dumps(summary, indent=2)
    prompt    = PROMPT_TEMPLATE.format(json_data=json_data)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a concise, data-driven market analyst."},
            {"role": "user",   "content": prompt}
        ],
        temperature=0.4,
        max_tokens=1000
    )

    report = response.choices[0].message.content

    os.makedirs("outputs", exist_ok=True)
    with open(REPORT_PATH, 'w') as f:
        f.write(report)

    print(f"✅ Insight report saved → {REPORT_PATH}\n")
    return report


def load_summary() -> dict:
    with open(SUMMARY_PATH, 'r') as f:
        return json.load(f)


if __name__ == "__main__":
    summary = load_summary()
    report  = generate_insight_report(summary)
    print("\n--- REPORT PREVIEW ---")
    print(report[:500] + "...")
