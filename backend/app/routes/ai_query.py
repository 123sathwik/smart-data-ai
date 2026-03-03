from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import os
import pandas as pd
import sqlite3
import numpy as np
import uuid
import time
import logging
from app.ai.router import route_query
from app.sql.sql_agent import generate_sql_query, execute_sql
from app.chatbot.llm_chat import generate_llm_answer
from app.services.dataset_registry import get_active_dataset
from typing import Optional

router = APIRouter(prefix="/ai-query", tags=["Enterprise AI Engine"])

DB_DATA_DIR = os.path.join("data", "database")
CLEANED_DATA_DIR = os.path.join("data", "cleaned")

class AIQueryRequest(BaseModel):
    question: str
    filename: Optional[str] = None

def generate_kpi_label(sql_query: str) -> str:
    """
    Enterprise Label Mapper: Converts raw SQL aggregations into business-friendly labels.
    """
    sql_upper = sql_query.upper()
    label_map = {
        "COUNT(PATIENT_ID)": "Total Patients",
        "AVG(GLUCOSE_LEVEL)": "Average Glucose Level",
        "AVG(BLOOD_PRESSURE)": "Average Blood Pressure",
        "AVG(CHOLESTEROL)": "Average Cholesterol",
        "SUM(BILL_AMOUNT)": "Total Revenue",
        "AVG(AGE)": "Average Age",
        "COUNT(*)": "Total Records"
    }
    
    if "COUNT" in sql_upper and "PATIENT_ID" in sql_upper:
        if "RECOVERED" in sql_upper: return "Recovered Patients"
        if "REFERRED" in sql_upper: return "Referred Patients"
            
    for sql_func, business_label in label_map.items():
        if sql_func in sql_upper: return business_label
            
    if "COUNT" in sql_upper: return "Total Count"
    if "AVG" in sql_upper: return "Average Metric"
    if "SUM" in sql_upper: return "Total Sum"
    return "Metric Value"

@router.post("/")
async def intelligent_query(request: AIQueryRequest):
    """
    Unified entry point for AI-powered analytics with enterprise-level 
    observability (request_id, execution_time) and standardized schema.
    """
    request_id = str(uuid.uuid4())
    start_time = time.time()
    mode = "unknown"

    try:
        filename = request.filename
        if not filename:
            filename = get_active_dataset()
            
        if not filename:
            return {
                "request_id": request_id,
                "mode": "error",
                "type": "error",
                "message": "No dataset uploaded yet. Please upload a CSV file first.",
                "confidence": "system",
                "execution_time_ms": 0
            }

        # V8: TRUE AUTO DASHBOARD INTENT DETECTION
        dashboard_keywords = ["dashboard", "overview", "summary", "report", "visualize all"]
        if any(word in request.question.lower() for word in dashboard_keywords):
            from app.dashboard_ai.dashboard_generator import generate_dashboard
            
            # Resolve absolute path for cleaning/profiling
            csv_file_path = os.path.join("data", "cleaned", filename)
            if not os.path.exists(csv_file_path):
                if not filename.startswith("cleaned_"):
                    csv_file_path = os.path.join("data", "cleaned", f"cleaned_{filename}")
            
            from app.core.dashboard_mode import DashboardMode
            result = generate_dashboard(csv_file_path, filename, mode=DashboardMode.QUERY, user_query=request.question)
            execution_time_ms = round((time.time() - start_time) * 1000, 2)
            
            dash_json = result["dashboard_json"]
            dash_json.update({
                "request_id": request_id,
                "execution_time_ms": execution_time_ms,
                "download_links": {
                    "json": f"/auto-dashboard/download/json/{result['dashboard_id']}",
                    "pdf": f"/auto-dashboard/export/pdf/{result['dashboard_id']}",
                    "png": f"/auto-dashboard/export/png/{result['dashboard_id']}"
                }
            })
            return dash_json

        mode = route_query(request.question)
        db_filename = filename.replace(".csv", ".db")
        if not db_filename.startswith("cleaned_"):
            db_filename = f"cleaned_{db_filename}"
        db_path = os.path.join(DB_DATA_DIR, db_filename)
        csv_file_path = os.path.join(CLEANED_DATA_DIR, db_filename.replace(".db", ".csv"))

        response_data = {}

        if mode in ["sql", "sql_chart"]:
            if not os.path.exists(db_path):
                raise HTTPException(status_code=400, detail="Dataset not found. Please upload file first.")
                
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute("PRAGMA table_info(dataset)")
            columns = [row[1] for row in cursor.fetchall()]
            conn.close()
            
            sql_query = generate_sql_query(request.question, columns)
            
            is_time_series = any(word in request.question.lower() for word in ["trend","over time","time series","growth","daily","monthly","yearly"])
            if is_time_series and "admission_date" in [c.lower() for c in columns]:
                if "ORDER BY" not in sql_query.upper():
                    sql_query += " ORDER BY admission_date ASC"
                elif "ADMISSION_DATE" not in sql_query.upper().split("ORDER BY")[-1]:
                    sql_query += ", admission_date ASC"

            result_data = execute_sql(db_path, sql_query)
            
            if not result_data:
                response_data = {
                    "mode": mode,
                    "type": "empty",
                    "answer": "No records found matching your query.",
                    "confidence": "rule_based_router"
                }
            elif len(result_data) == 1 and len(result_data[0]) <= 1:
                response_data = {
                    "mode": "sql_kpi",
                    "type": "kpi",
                    "value": list(result_data[0].values())[0] if result_data[0] else 0,
                    "label": generate_kpi_label(sql_query),
                    "confidence": "rule_based_router"
                }
            elif mode == "sql_chart":
                response_data = {
                    "mode": "sql_chart",
                    "type": "chart",
                    "chart_type": "line" if is_time_series else "bar",
                    "generated_sql": sql_query,
                    "data": result_data,
                    "confidence": "rule_based_router"
                }
            else:
                response_data = {
                    "mode": "sql",
                    "type": "table",
                    "generated_sql": sql_query,
                    "results": result_data,
                    "confidence": "rule_based_router"
                }

        elif mode == "ml":
            response_data = {
                "mode": "ml",
                "type": "instruction",
                "answer": "Predictive query detected. Please use the /predict endpoint with relevant data features for model inference.",
                "confidence": "rule_based_router"
            }

        elif mode == "llm":
            if not os.path.exists(csv_file_path):
                raise HTTPException(status_code=400, detail="Data source missing for LLM analysis.")
            df = pd.read_csv(csv_file_path)
            answer = generate_llm_answer(df, request.question)
            response_data = {
                "mode": "llm",
                "type": "explanation",
                "answer": answer,
                "confidence": "generated_by_llm"
            }

        execution_time_ms = round((time.time() - start_time) * 1000, 2)
        response_data.update({
            "request_id": request_id,
            "execution_time_ms": execution_time_ms
        })

        logging.info(f"request_id={request_id} | endpoint=/ai-query | question={request.question} | mode={mode} | execution_time_ms={execution_time_ms}")
        return response_data

    except HTTPException as e:
        execution_time_ms = round((time.time() - start_time) * 1000, 2)
        logging.error(f"request_id={request_id} | error={e.detail} | execution_time_ms={execution_time_ms}")
        return {
            "request_id": request_id,
            "error": e.detail,
            "confidence": "system_error",
            "execution_time_ms": execution_time_ms
        }
    except Exception as e:
        execution_time_ms = round((time.time() - start_time) * 1000, 2)
        logging.error(f"request_id={request_id} | error={str(e)} | execution_time_ms={execution_time_ms}")
        return {
            "request_id": request_id,
            "error": str(e),
            "confidence": "system_error",
            "execution_time_ms": execution_time_ms
        }
