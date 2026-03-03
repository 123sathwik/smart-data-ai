from groq import Groq
import os
import pandas as pd
from dotenv import load_dotenv
from pathlib import Path

# Explicitly load from backend root
env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=env_path)

# Debug logging
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("DEBUG: GROQ_API_KEY NOT FOUND")
else:
    print(f"DEBUG: GROQ_API_KEY FOUND: {api_key[:6]}*****")

def generate_llm_answer(df: pd.DataFrame, question: str):
    """
    Analyzes dataset and generates a response using Groq LLM.
    """
    if not api_key or api_key == "your_groq_api_key_here":
        raise ValueError("GROQ_API_KEY is missing or not configured in .env file.")

    try:
        # Initialize Groq client
        client = Groq(api_key=api_key)

        # 1. Dataset Summary Preparation
        rows = len(df)
        cols = list(df.columns)
        
        # Numeric Means
        numeric_df = df.select_dtypes(include="number")
        means = numeric_df.mean().to_dict() if not numeric_df.empty else {}
        
        # Categorical Distributions (Top 3 for each)
        cat_cols = df.select_dtypes(include=["object", "category"]).columns
        categorical_summary = {}
        for col in cat_cols:
            categorical_summary[col] = df[col].value_counts().head(3).to_dict()

        # 2. Construct Prompt
        full_prompt = f"""
You are an expert Data Analyst AI.
Analyze the dataset summary and answer the user's question clearly and professionally.

Dataset Summary:
- Total Rows: {rows}
- Total Columns: {cols}
- Numeric Means (per column): {means}
- Categorical Distributions (Top 3 per column): {categorical_summary}

User Question:
{question}

Provide a detailed, professional analytical explanation. If the data provided doesn't directly answer the question, explain why and provide the closest relevant insights.
"""

        # 3. API Call
        try:
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": "You are an expert data analyst who provides clear, actionable insights based on data summaries."},
                    {"role": "user", "content": full_prompt}
                ],
                temperature=0.2 # Lower temperature for analytical consistency
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Groq API Error: {str(e)}"

    except Exception as e:
        return f"Error communicating with Groq LLM: {str(e)}"
