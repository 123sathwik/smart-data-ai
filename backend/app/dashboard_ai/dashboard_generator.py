import os
import json
import uuid
import logging
import pandas as pd
from datetime import datetime
from app.core.dashboard_mode import DashboardMode
from app.dashboard_ai.dataset_profiler import profile_dataset
from app.dashboard_ai.visualization_planner import plan_visualizations
from app.dashboard_ai.export_engine import generate_dashboard_pdf, generate_dashboard_png
from app.services.chart_renderer import render_charts
from app.services.dashboard_intelligence import analyze_dataset
from app.sql.sql_agent import execute_sql

logger = logging.getLogger("smartdata")

# V10/Phase 8: Storage architecture
STORAGE_DIR = "storage"
DASHBOARDS_ROOT = os.path.join(STORAGE_DIR, "dashboards")
DB_DATA_DIR = os.path.join("data", "database")
os.makedirs(DASHBOARDS_ROOT, exist_ok=True)

def generate_dashboard(file_path: str, filename: str, mode: DashboardMode, user_query: str = None):
    """
    Unified Orchestration for Dashboards (Phase 8).
    """
    try:
        dashboard_id = str(uuid.uuid4())
        dashboard_folder = os.path.join(DASHBOARDS_ROOT, dashboard_id)
        os.makedirs(dashboard_folder, exist_ok=True)
        
        # Load data for intelligence
        df = pd.read_csv(file_path)
        
        if mode == DashboardMode.QUERY:
            dashboard_plan = generate_query_dashboard(df, user_query)
        else:
            dashboard_plan = generate_ai_dashboard(df)
            
        # Common infrastructure: Database path for SQL execution
        db_filename = filename.replace(".csv", ".db")
        if not db_filename.startswith("cleaned_"):
            db_filename = f"cleaned_{db_filename}"
        db_path = os.path.join(DB_DATA_DIR, db_filename)
        
        # Execute SQL for components if they have queries
        if os.path.exists(db_path):
            for component in dashboard_plan.get("layout", []):
                try:
                    sql_query = component.get("query")
                    if sql_query:
                        result_data = execute_sql(db_path, sql_query)
                        component["data"] = result_data
                        if component["type"] == "kpi" and result_data:
                            component["value"] = list(result_data[0].values())[0]
                except Exception as sql_err:
                    logger.error(f"SQL failed for component: {str(sql_err)}")
                    component["data"] = []

        # Enrich with Global Metadata
        dashboard_plan.update({
            "mode": mode,
            "dashboard_id": dashboard_id,
            "source_file": filename,
            "generated_at": datetime.now().isoformat(),
            "status": "ready"
        })
        
        # Save JSON
        json_path = os.path.join(dashboard_folder, "dashboard.json")
        with open(json_path, "w") as f:
            json.dump(dashboard_plan, f, indent=4)
            
        # Render Charts & Exports (PNG/PDF)
        render_charts(dashboard_plan, dashboard_folder)
        generate_dashboard_pdf(dashboard_plan, dashboard_folder)
        generate_dashboard_png(dashboard_plan, dashboard_folder)
        
        print(f"[{mode.upper()}] Dashboard Created: {dashboard_id}")

        return {
            "dashboard_id": dashboard_id,
            "dashboard_json": dashboard_plan,
            "files": {"json": "dashboard.json", "pdf": "report.pdf", "png": "snapshot.png"},
            "folder": dashboard_folder
        }
    except Exception as e:
        logger.error(f"Generate Dashboard ({mode}) Error: {str(e)}")
        raise e

def generate_query_dashboard(df, query):
    """
    Flow 1: User-driven Query Dashboard
    """
    charts = []
    layout = []
    
    # Simple rule-based planning for query mode as requested
    if query:
        q = query.lower()
        if "age" in q:
            # We add a component that looks like our V9 layout items
            charts.append({
                "id": "query_age_hist",
                "type": "chart",
                "chart_type": "bar", # Using bar for general hist data in frontend
                "title": "Age Distribution",
                "query": "SELECT age, COUNT(*) as count FROM data GROUP BY age",
                "description": "Showing records grouped by age based on your query."
            })
        if "gender" in q or "sex" in q:
            charts.append({
                "id": "query_gender_bar",
                "type": "chart",
                "chart_type": "bar",
                "title": "Gender Breakdown",
                "query": "SELECT gender, COUNT(*) as count FROM data GROUP BY gender",
                "description": f"Targeted analysis for gender distribution."
            })
            
    # Default KPI
    kpis = [{
        "id": "query_records_kpi",
        "type": "kpi",
        "title": "Total Records",
        "query": "SELECT COUNT(*) FROM data",
        "value": len(df)
    }]
    
    layout = kpis + charts
    
    return {
        "dashboard_type": "query_dashboard",
        "dashboard_title": f"Query: '{query}'" if query else "Data Search Results",
        "layout": layout,
        "metrics": {"total_records": len(df)}
    }

def generate_ai_dashboard(df):
    """
    Flow 2: Fully Autonomous AI Dashboard
    """
    intelligence = analyze_dataset(df)
    
    # Convert Intelligence Recommendations into Dashboard Layout
    layout = []
    
    # Add KPIs
    for i, col in enumerate(intelligence["kpis"]["top_numeric_columns"]):
        layout.append({
            "id": f"ai_kpi_{i}",
            "type": "kpi",
            "title": f"Avg {col}",
            "query": f"SELECT AVG({col}) FROM data",
            "value": 0 # Will be filled by execution layer
        })
        
    # Add Recommended Charts
    for i, rec in enumerate(intelligence["recommended_charts"]):
        query = f"SELECT {rec['x']}, {rec['y']} FROM data LIMIT 100" if 'y' in rec else f"SELECT {rec['x']}, COUNT(*) as count FROM data GROUP BY {rec['x']}"
        layout.append({
            "id": f"ai_chart_{i}",
            "type": "chart",
            "chart_type": rec["chart_type"],
            "title": rec["title"],
            "query": query,
            "description": f"Automatically generated {rec['chart_type']} chart."
        })
        
    return {
        "dashboard_type": "ai_dashboard",
        "dashboard_title": "AI Autonomous Intelligence",
        "layout": layout,
        "intelligence": intelligence,
        "correlations": intelligence["relationships"],
        "summary": intelligence["executive_summary"]
    }
