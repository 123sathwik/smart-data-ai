from fastapi import APIRouter
import pandas as pd
import uuid
import os
from app.services.session_store import get_dataset

router = APIRouter(tags=["AI Auto Dashboard"])

# In-memory storage for immediate reliability
dashboards = {}

@router.post("/auto-dashboard")
async def create_auto_dashboard():
    """
    Simplified Auto Dashboard generation.
    Loads latest.csv and generates KPIs/Charts directly.
    """
    dataset_path = get_dataset()

    if not dataset_path:
        return {
            "error": "Dataset not found. Please upload a CSV first."
        }

    try:
        # Load dataset
        df = pd.read_csv(dataset_path)

        dashboard_id = str(uuid.uuid4())

        dashboard = {
            "dashboard_id": dashboard_id,
            "title": "AI Intelligence Dashboard",
            "kpis": [],
            "charts": []
        }

        # -------- KPIs --------
        dashboard["kpis"].append({
            "title": "Total Records",
            "value": len(df)
        })

        numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns
        categorical_cols = df.select_dtypes(include=["object"]).columns

        for col in numeric_cols[:2]:
            dashboard["kpis"].append({
                "title": f"Average {col}",
                "value": round(float(df[col].mean()), 2)
            })

        # -------- Charts --------
        # CATEGORICAL → BAR CHART
        for col in categorical_cols[:1]:
            grouped = df[col].value_counts().reset_index()
            grouped.columns = ["name", "value"]

            dashboard["charts"].append({
                "type": "bar",
                "title": f"{col} Distribution",
                "data": grouped.to_dict(orient="records"),
                "xKey": "name",
                "yKey": "value"
            })

        # NUMERIC → DISTRIBUTION (BAR)
        for col in df.columns:
            if col.lower().endswith("id"):
                continue

            if df[col].dtype in ["int64", "float64"]:
                # ✅ SAFE VERSION: Drop nulls and ensure float type for binning
                hist = (
                    df[col]
                    .dropna()
                    .astype(float)
                    .value_counts(bins=8)
                    .reset_index()
                )
                
                if len(hist) == 0:
                    continue

                hist.columns = ["range", "count"]
                # Convert Interval objects to strings for JSON
                hist["range"] = hist["range"].astype(str)

                # 🔥 FILTER BAD CHARTS: Only append if we have data points
                dashboard["charts"].append({
                    "type": "bar",
                    "title": f"{col} Distribution",
                    "data": hist.to_dict(orient="records"),
                    "xKey": "range",
                    "yKey": "count"
                })

        dashboards[dashboard_id] = dashboard

        return {"dashboard_id": dashboard_id}
        
    except Exception as e:
        return {"error": f"Failed to generate dashboard: {str(e)}"}


@router.get("/auto-dashboard/{dashboard_id}")
async def get_dashboard(dashboard_id: str):
    """
    Retrieve dashboard from in-memory state.
    """
    if dashboard_id not in dashboards:
        return {"detail": "Dashboard not found"}
        
    return dashboards[dashboard_id]
