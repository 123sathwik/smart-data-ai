from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import os
import pandas as pd
import sqlite3
from app.sql.sql_agent import generate_sql_query, execute_sql

router = APIRouter(prefix="/sql-chat", tags=["SQL Chat"])

DB_DATA_DIR = os.path.join("data", "database")

class SQLChatRequest(BaseModel):
    question: str
    filename: str

@router.post("/")
async def sql_chat_with_data(request: SQLChatRequest):
    # Determine DB path from filename
    # Assuming filename is the original or cleaned CSV filename
    # We normalized it in upload.py to cleaned_filename.replace(".csv", ".db")
    
    db_filename = request.filename.replace(".csv", ".db")
    if not db_filename.startswith("cleaned_"):
        db_filename = f"cleaned_{db_filename}"
        
    db_path = os.path.join(DB_DATA_DIR, db_filename)
    
    if not os.path.exists(db_path):
        raise HTTPException(status_code=404, detail=f"Database for '{request.filename}' not found. Please upload the file first.")
    
    try:
        # 1. Get column names
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA table_info(dataset)")
        columns = [row[1] for row in cursor.fetchall()]
        conn.close()
        
        # 2. Generate SQL
        generated_sql = generate_sql_query(request.question, columns)
        
        # 3. Execute SQL
        result = execute_sql(db_path, generated_sql)
        
        return {
            "question": request.question,
            "generated_sql": generated_sql,
            "result": result
        }
        
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"NL2SQL Error: {str(e)}")
