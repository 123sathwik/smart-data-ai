import pandas as pd
from app.services.intent_classifier import classify_intent
from app.services.security_guard import is_safe_query

def generate_insight(df):
    """
    Generates a high-level automated insight from a result set.
    """
    if df.empty:
        return "No significant patterns detected in the current query segment."
    
    top_row = df.iloc[0].to_dict()
    insight_parts = [f"{k}: {v}" for k, v in top_row.items()]
    return f"Key analytical observation: {', '.join(insight_parts)}"

def error_response(message):
    """
    Standardized failure response for high frontend stability.
    """
    return {
        "status": "error",
        "message": message,
        "columns": [],
        "data": [],
        "chart_type": None,
        "insight": None
    }

def build_response(question, df_result, chart_type):
    """
    Standardizes the analysis response structure. Ensures null-safety.
    """
    if df_result is None or df_result.empty:
        return {
            "status": "success",
            "question": question,
            "columns": [],
            "data": [],
            "chart_type": None,
            "insight": "The requested analytical segment contains no records."
        }

    return {
        "status": "success",
        "question": question,
        "columns": list(df_result.columns),
        "data": df_result.to_dict(orient="records"),
        "chart_type": chart_type,
        "insight": generate_insight(df_result)
    }

def executive_ai_engine(question: str, df: pd.DataFrame):
    """
    Stabilized KPI Engine using pure Pandas logic.
    Ensures 100% dialect-safe analytical processing.
    """
    # 1. Security Check
    if not is_safe_query(question):
        return {
            "status": "blocked",
            "message": "Security Alert: Destructive/Illegal operations are prohibited.",
            "data": [],
            "chart_type": None
        }

    # 2. Intent Classification
    intent = classify_intent(question)
    q = question.lower()

    try:
        # 3. Handle Direct KPI Logic (Deterministic Path)

        # COUNT INTENT
        if intent == "count":
            target_col = next((col for col in df.columns if col.lower() in q), None)
            if target_col:
                result = df.groupby(target_col).size().reset_index(name="count")
                result = result.sort_values("count", ascending=False)
                return build_response(question, result, "bar")

        # KPI / AGGREGATION INTENT
        if intent == "aggregation":
            # RECOVERY RATE (Normalized categorical comparison)
            if "recovery rate" in q or "recovery" in q:
                # Find group (Diagnosis or Gender)
                group_col = next((c for c in df.columns if "diagnosis" in q and "diagnosis" in c.lower() or "gender" in q and "gender" in c.lower()), None)
                outcome_col = next((c for c in df.columns if "outcome" in c.lower()), None)

                if group_col and outcome_col:
                    # Compare against normalized lowercase 'recovered'
                    result = df.groupby(group_col)[outcome_col] \
                        .apply(lambda x: (x == "recovered").mean()) \
                        .reset_index(name="recovery_rate")
                    result["recovery_rate"] = result["recovery_rate"].round(4)
                    return build_response(question, result, "bar")

            # AVERAGE VALUE (Numeric KPI)
            for col in df.columns:
                if col.lower() in q and pd.api.types.is_numeric_dtype(df[col]):
                    group_col = next((c for c in df.columns if "by" in q and c.lower() in q and c.lower() != col.lower()), None)
                    if not group_col:
                         group_col = next((c for c in df.columns if c.lower() in ["diagnosis", "gender", "department"]), None)
                    
                    if group_col:
                        result = df.groupby(group_col)[col].mean().reset_index()
                    else:
                        result = pd.DataFrame({f"Average {col}": [df[col].mean()]})
                    
                    return build_response(question, result, "bar")

        # TIME-SERIES INTENT (Pandas Date Logic - Shell Injection Safe)
        if intent == "time_series":
            date_col = next((c for c in df.columns if "date" in c.lower() or "admission" in c.lower()), None)
            if date_col and pd.api.types.is_datetime64_any_dtype(df[date_col]):
                df_timed = df.dropna(subset=[date_col]).copy()
                df_timed["year_month"] = df_timed[date_col].dt.to_period("M")
                
                result = df_timed.groupby("year_month").size().reset_index(name="admissions")
                result["year_month"] = result["year_month"].astype(str)
                return build_response(question, result, "line")
            else:
                return error_response("Time-series analysis failed: Admission/Date column not found or invalid.")

    except Exception as e:
        return error_response(f"KPI Stabilization Layer Error: {str(e)}")

    # 4. Fallback for Complex Reasoning
    return {
        "status": "clarification_required",
        "message": "Specific metric/dimension not detected. Falling back to neural SQL generation.",
        "data": [],
        "chart_type": None
    }
