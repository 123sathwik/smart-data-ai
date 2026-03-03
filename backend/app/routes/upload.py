from fastapi import APIRouter, UploadFile, File, HTTPException
import os
from app.services.session_store import set_dataset
from fastapi.responses import FileResponse
import pandas as pd
import io
import sqlite3
from app.services.data_cleaner import clean_dataset
from app.services.problem_detector import detect_problem_type
from app.ml_engine.model_trainer import train_model
from app.services.dataset_registry import set_active_dataset

router = APIRouter(prefix="/upload", tags=["Upload"])

CLEANED_DATA_DIR = os.path.join("data", "cleaned")
DB_DATA_DIR = os.path.join("data", "database")
os.makedirs(CLEANED_DATA_DIR, exist_ok=True)
os.makedirs(DB_DATA_DIR, exist_ok=True)

@router.post("/")
async def upload_csv(file: UploadFile = File(...)):
    # Check if the file is a CSV
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload a CSV file.")
    
    try:
        # Read the file content
        contents = await file.read()
        df = pd.read_csv(io.BytesIO(contents))
        rows_before = len(df)
        
        # Clean the dataset
        cleaned_df, cleaning_report = clean_dataset(df)
        rows_after = len(cleaned_df)
        
        # Detect problem type
        problem_detection = detect_problem_type(cleaned_df)
        problem_type = problem_detection.get("problem_type")
        suggested_target = problem_detection.get("suggested_target")
        
        # Auto Model Training
        model_results = None
        if problem_type in ["Classification", "Regression"]:
            model_results = train_model(cleaned_df, suggested_target, problem_type, model_name=file.filename)
        
        # Save cleaned file
        cleaned_filename = f"cleaned_{file.filename}"
        cleaned_file_path = os.path.join(CLEANED_DATA_DIR, cleaned_filename)
        cleaned_df.to_csv(cleaned_file_path, index=False)
        set_dataset(cleaned_file_path)
        
        # Convert to SQLite
        db_filename = cleaned_filename.replace(".csv", ".db")
        db_path = os.path.join(DB_DATA_DIR, db_filename)
        try:
            conn = sqlite3.connect(db_path)
            cleaned_df.to_sql("dataset", conn, if_exists="replace", index=False)
            conn.close()
            db_status = "success"
        except Exception as db_e:
            db_status = f"error: {str(db_e)}"
        
        # Register as active dataset
        set_active_dataset(cleaned_filename)
        
        return {
            "filename": file.filename,
            "rows_before": rows_before,
            "rows_after": rows_after,
            "cleaning_report": cleaning_report,
            "problem_detection": problem_detection,
            "model_results": model_results,
            "download_cleaned_file": f"/upload/download/{cleaned_filename}"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing CSV: {str(e)}")
    finally:
        await file.close()

@router.get("/download/{filename}")
async def download_file(filename: str):
    file_path = os.path.join(CLEANED_DATA_DIR, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    
    return FileResponse(path=file_path, filename=filename, media_type='text/csv')
