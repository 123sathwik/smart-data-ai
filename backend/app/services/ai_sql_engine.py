import pandas as pd
import sqlite3
import os
from groq import Groq
from app.services.session_store import get_dataset

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 🔥 List of possible active Groq models (auto fallback)
MODEL_CANDIDATES = [
    "llama-3.1-8b-instant",
    "llama-3.1-70b-versatile",
    "gemma2-9b-it",
    "qwen-2.5-7b-instruct",
]


def call_llm(messages, temperature=0):
    """
    Try models one by one until one works.
    Ensures high availability even during model-specific rate limits or outages.
    """
    last_error = None

    for model in MODEL_CANDIDATES:
        try:
            response = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            last_error = str(e)
            continue

    raise Exception(f"All models failed. Last error: {last_error}")


def choose_chart_type(df):
    if len(df.columns) == 2:
        if pd.api.types.is_numeric_dtype(df[df.columns[1]]):
            return "bar"
    if len(df.columns) >= 3:
        return "line"
    return None


def generate_insight(query, df):

    if df.empty:
        return "No meaningful insight could be generated because the result set is empty."

    preview = df.head(10).to_string(index=False)

    prompt = f"""
You are a senior enterprise data analyst.

User question:
{query}

Query result preview:
{preview}

Write:
1. Executive Summary
2. Key Insight
3. Business Impact
4. Recommended Next Action
"""

    messages = [{"role": "user", "content": prompt}]
    return call_llm(messages, temperature=0.3)


def run_ai_query(natural_query: str):

    dataset_path = get_dataset()
    if not dataset_path:
        return {"error": "Dataset not uploaded. Please upload CSV first."}

    try:
        df = pd.read_csv(dataset_path)

        conn = sqlite3.connect(":memory:")
        df.to_sql("data", conn, index=False, if_exists="replace")

        columns = ", ".join(df.columns)

        sql_prompt = f"""
You are an expert SQLite analyst.

Table name: data
Available columns: {columns}

Rules:
- Use only the given table and columns.
- Use SQLite syntax.
- Use GROUP BY when aggregating.
- Use ORDER BY + LIMIT for highest/lowest.
- Return ONLY valid SQL. No backticks or explanations.

User question:
{natural_query}
"""

        sql_query = call_llm(
            [{"role": "user", "content": sql_prompt}],
            temperature=0
        )
        
        # Defensive strip for LLM decorators
        if sql_query.startswith("```"):
            sql_query = sql_query.replace("```sql", "").replace("```", "").strip()

        result = pd.read_sql_query(sql_query, conn)
        conn.close()

        chart_type = choose_chart_type(result)
        insight = generate_insight(natural_query, result)

        return {
            "data": result.to_dict(orient="records"),
            "columns": list(result.columns),
            "generated_sql": sql_query,
            "chart_type": chart_type,
            "insight": insight
        }

    except Exception as e:
        return {
            "error": f"Intelligence Engine Error: {str(e)}"
        }
