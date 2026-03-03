import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import accuracy_score, mean_squared_error, confusion_matrix
import joblib
import os
import math

MODEL_PATH = os.path.join("data", "models")
os.makedirs(MODEL_PATH, exist_ok=True)

def train_model(df: pd.DataFrame, target_column: str, problem_type: str, model_name: str = "default_model"):
    """
    Automatically trains a model based on the problem type.
    Includes feature importance, confusion matrix, and automated explanation.
    Saves the model and feature names to disk for later prediction.
    """
    if problem_type == "Time Series":
        return {
            "message": "Time Series modeling coming soon",
            "model_used": None,
            "explanation": "Time Series modeling is currently under development."
        }
    
    if problem_type == "Clustering" or not target_column:
        return {
            "message": "Automatic training for Clustering/Unsupervised learning not yet implemented",
            "model_used": None,
            "explanation": "Clustering analysis was suggested, but model training is not yet implemented for this type."
        }

    try:
        # Preprocessing
        # 1. Drop rows with missing target
        df = df.dropna(subset=[target_column])
        
        if len(df) < 10:
            return {
                "message": "Dataset too small for reliable training (minimum 10 rows required after dropping nulls).",
                "model_used": None,
                "explanation": "The dataset provided is too small for machine learning training."
            }

        # 2. Separate X and y
        y = df[target_column]
        X = df.drop(columns=[target_column])
        
        # 3. Handle datetime columns (Drop them from feature set)
        datetime_cols = X.select_dtypes(include=["datetime64[ns]", "datetime"]).columns
        X = X.drop(columns=datetime_cols)
        
        # 4. Encode categorical features
        X = pd.get_dummies(X, drop_first=True)
        feature_names = X.columns.tolist()
        
        # 5. Split data (80/20)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        results = {
            "train_size": len(X_train),
            "test_size": len(X_test),
            "feature_importance": {},
            "confusion_matrix": [],
            "explanation": ""
        }

        # 6. Training and Evaluation
        if problem_type == "Classification":
            model = RandomForestClassifier(n_estimators=100, random_state=42)
            model.fit(X_train, y_train)
            predictions = model.predict(X_test)
            
            acc = accuracy_score(y_test, predictions)
            results["model_used"] = "RandomForestClassifier"
            results["accuracy"] = float(acc)
            
            # Feature Importance
            importances = model.feature_importances_
            feat_imp = sorted(zip(feature_names, importances), key=lambda x: x[1], reverse=True)[:10]
            results["feature_importance"] = {name: float(imp) for name, imp in feat_imp}
            
            # Confusion Matrix
            cm = confusion_matrix(y_test, predictions)
            results["confusion_matrix"] = cm.tolist()
            
            top_features = ", ".join([f"'{name}'" for name, _ in feat_imp[:3]])
            results["explanation"] = (
                f"RandomForestClassifier was selected because the target column '{target_column}' contains categorical values. "
                f"The model achieved an accuracy of {acc*100:.2f}%. "
                f"The most influential features were {top_features}."
            )
            
        elif problem_type == "Regression":
            model = RandomForestRegressor(n_estimators=100, random_state=42)
            model.fit(X_train, y_train)
            predictions = model.predict(X_test)
            
            mse = mean_squared_error(y_test, predictions)
            rmse = math.sqrt(mse)
            results["model_used"] = "RandomForestRegressor"
            results["rmse"] = float(rmse)
            
            results["explanation"] = f"RandomForestRegressor was selected because the target column '{target_column}' is numeric."
            
        # 7. Save Model and Metadata
        save_data = {
            "model": model,
            "feature_names": feature_names,
            "problem_type": problem_type,
            "target_column": target_column
        }
        
        # Sanitize model name
        safe_model_name = "".join([c if c.isalnum() else "_" for c in model_name])
        joblib.dump(save_data, os.path.join(MODEL_PATH, f"{safe_model_name}.joblib"))
        
        return results

    except Exception as e:
        return {
            "error": f"Model training failed: {str(e)}",
            "model_used": None,
            "explanation": "An error occurred during the model training process."
        }
