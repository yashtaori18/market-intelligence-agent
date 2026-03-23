# src/ai/nl_query_engine.py

import pandas as pd
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MASTER_PATH = "data/processed/master_clean.csv"

NL_PROMPT = """
You are a Python/Pandas expert. You have a dataframe called `df` with these columns:
['company_name', 'sector', 'sub_vertical', 'city', 'investors', 'stage',
 'amount_usd', 'date', 'source', 'company_profile', 'incubation_center',
 'funding_bucket', 'region', 'sector_category', 'cluster_label']

The user asked: "{question}"

IMPORTANT RULES:
- Always use na=False when using .str.contains() to handle NaN values
- Always use .fillna('') or .dropna() before string operations
- Store result in a variable called `result`
- Do NOT use print(), do NOT import anything
- Do NOT include explanation or markdown, just raw pandas code

Example:
User: Which sector has the most deals?
Code: result = df['sector_category'].value_counts().head(1)

User: Which company raised the most in 2025?
Code: result = df[df['date'].fillna('').str.contains('2025', na=False)].sort_values('amount_usd', ascending=False).head(1)
"""


def run_nl_query(question: str) -> tuple:
    df = pd.read_csv(MASTER_PATH)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You only write Pandas code. No explanation."},
            {"role": "user",   "content": NL_PROMPT.format(question=question)}
        ],
        temperature=0.1,
        max_tokens=200
    )

    code = response.choices[0].message.content.strip()
    code = code.replace("```python", "").replace("```", "").strip()

    local_vars = {'df': df, 'pd': pd}
    try:
        exec(code, {}, local_vars)
        result = local_vars.get('result', "No result returned")
    except Exception as e:
        result = f"Error executing query: {str(e)}"

    return result, code


if __name__ == "__main__":
    question = "Which city has the most funded startups?"
    result, code = run_nl_query(question)
    print(f"Question: {question}")
    print(f"Code: {code}")
    print(f"Result:\n{result}")
