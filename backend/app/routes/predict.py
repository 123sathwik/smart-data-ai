from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import os
import pandas as pd
import joblib
import numpy as np

from app.services.dataset_registry import get_active_dataset
from typing import Optional

router = APIRouter(prefix="/predict", tags=["ML Prediction"])

MODEL_PATH = os.path.join("data", "models")

class PredictionRequest(BaseModel):
    filename: Optional[str] = None
    features: Optional[dict] = {}

@router.post("/")
async def predict(request: PredictionRequest):
    """
    Loads a trained model and performs inference based on provided features.
    """
    filename = request.filename or get_active_dataset()
    
    if not filename:
         return {
            "mode": "error",
            "message": "No model available. Please upload and train a dataset first."
        }

    safe_model_name = "".join([c if c.isalnum() else "_" for c in filename])
    model_file = os.path.join(MODEL_PATH, f"{safe_model_name}.joblib")
    
    if not os.path.exists(model_file):
        return {
            "mode": "error",
            "message": f"Model for {filename} not trained yet."
        }
    
    try:
        # 1. Load Model and Metadata
        saved_data = joblib.load(model_file)
        model = saved_data["model"]
        feature_names = saved_data["feature_names"]
        problem_type = saved_data["problem_type"]
        
        # 2. Align Features
        # Create a DataFrame from the input features to handle One-Hot Encoding consistency
        input_df = pd.DataFrame([request.features])
        
        # Perform same encoding as training (pd.get_dummies)
        input_encoded = pd.get_dummies(input_df)
        
        # Ensure all training features are present, fill missing with 0
        final_features = pd.DataFrame(columns=feature_names)
        for col in feature_names:
            if col in input_encoded.columns:
                final_features[col] = input_encoded[col]
            else:
                final_features[col] = 0
                
        # Ensure correct column order
        final_features = final_features[feature_names]
        
        # 3. Perform Prediction
        prediction = model.predict(final_features)
        
        response = {
            "type": "prediction",
            "model": model.__class__.__name__,
            "prediction": prediction[0]
        }
        
        # 4. Add Confidence for Classification
        if problem_type == "Classification" and hasattr(model, "predict_proba"):
            confidence = model.predict_proba(final_features).max()
            response["confidence"] = float(confidence)
            
        return response

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Inference Error: {str(e)}")
