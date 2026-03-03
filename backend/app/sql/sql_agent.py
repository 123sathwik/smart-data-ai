from groq import Groq
import os
import pandas as pd
import sqlite3
import re
from dotenv import load_dotenv
from pathlib import Path

# Explicitly load from backend root
env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=env_path)

api_key = os.getenv("GROQ_API_KEY")

def generate_sql_query(question: str, columns: list):
    """
    Generates a SELECT SQL query from a natural language question using Groq.
    """
    if not api_key or api_key == "your_groq_api_key_here":
        raise ValueError("GROQ_API_KEY is missing or not configured in .env file.")

    try:
        client = Groq(api_key=api_key)
        
        columns_str = ", ".join(columns)
        
        prompt = f"""
You are an expert SQL generator for SQLite.
Table Name: dataset
Available Columns: {columns_str}

Generate ONLY a valid SQLite SELECT query based on the following user question.
Do not include any explanations, formatting, or markdown backticks. 
Return ONLY the raw SQL string.

User Question: {question}
"""

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a specialized SQL generation agent. You only output raw SQL SELECT statements."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.0
        )

        sql_query = response.choices[0].message.content.strip()
        
        # Strip potential markdown code blocks if the LLM ignores instructions
        sql_query = re.sub(r"```[a-zA-Z]*\n?", "", sql_query)
        sql_query = sql_query.replace("```", "").strip()
        
        return sql_query

    except Exception as e:
        raise Exception(f"Failed to generate SQL: {str(e)}")

def execute_sql(db_path: str, sql_query: str):
    """
    Executes a SELECT SQL query and returns the result as a list of dictionaries.
    """
    # Safety Guard: Only allow SELECT
    forbidden_keywords = ["DROP", "DELETE", "UPDATE", "ALTER", "INSERT", "TRUNCATE", "CREATE", "GRANT", "REVOKE"]
    if any(keyword in sql_query.upper() for keyword in forbidden_keywords):
        raise ValueError("Only SELECT queries are allowed for safety reasons.")

    try:
        conn = sqlite3.connect(db_path)
        # We use pandas for easy execution and conversion
        df_result = pd.read_sql_query(sql_query, conn)
        conn.close()
        
        return df_result.to_dict(orient="records")
    except Exception as e:
        raise Exception(f"SQL Execution Error: {str(e)}")
