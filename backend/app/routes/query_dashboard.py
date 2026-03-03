from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import pandas as pd
from app.services.session_store import get_dataset
from app.services.kpi_engine import executive_ai_engine
from app.services.ai_sql_engine import run_ai_query

from app.services.data_normalizer import normalize_dataframe

router = APIRouter(tags=["Query Dashboard"])

class QueryRequest(BaseModel):
    query: str

@router.post("/query-dashboard")
def query_dashboard(request: QueryRequest):
    """
    High-Reliability Query Portal.
    Uses a hybrid approach with pre-normalized data.
    """
    try:
        dataset_path = get_dataset()
        if not dataset_path:
            return {
                "status": "error",
                "message": "Dataset not uploaded. Please upload a CSV first.",
                "data": [],
                "columns": [],
                "chart_type": None
            }

        # Load & Normalize Dataset
        df = pd.read_csv(dataset_path)
        df = normalize_dataframe(df)
        
        # 🛡️ LAYER 1: Specialized KPI Engine (Defensive & Precise)
        result = executive_ai_engine(request.query, df)

        # 🤖 LAYER 2: AI SQL Engine (Flexible Fallback)
        # If the KPI engine is unsure, we let the LLM take a crack at it
        if result.get("status") == "clarification_required":
            ai_result = run_ai_query(request.query)
            
            if "error" not in ai_result:
                # Map LLM result to our standard response structure
                return {
                    "status": "success",
                    "question": request.query,
                    "columns": ai_result.get("columns", []),
                    "data": ai_result.get("data", []),
                    "chart_type": ai_result.get("chart_type", "bar"),
                    "insight": ai_result.get("insight", "AI-generated neural mapping complete."),
                    "generated_sql": ai_result.get("generated_sql")
                }

        # 🛡️ FINAL SAFETY: Ensure never returning None
        if result is None:
            return {
                "status": "error",
                "message": "Analysis engine reached an indeterminate state.",
                "data": [],
                "columns": [],
                "chart_type": None
            }

        return result

    except Exception as e:
        # Standardized Error Response for Frontend Stability
        return {
            "status": "error",
            "message": f"System Analysis Exception: {str(e)}",
            "data": [],
            "columns": [],
            "chart_type": None
        }
