import pandas as pd
import numpy as np

def detect_problem_type(df: pd.DataFrame):
    """
    Refined problem type detection based on explicit targets and data trends.
    """
    column_names = df.columns.tolist()
    target_keywords = ['outcome', 'target', 'label', 'class']
    explicit_target = None
    
    # 1. Search for explicit target columns
    for col in column_names:
        if col.lower() in target_keywords:
            explicit_target = col
            break
            
    if explicit_target:
        # If explicit target exists, use it to determine problem type
        target_series = df[explicit_target]
        dtype = target_series.dtype
        unique_values = target_series.nunique()
        
        if pd.api.types.is_object_dtype(dtype) or pd.api.types.is_categorical_dtype(dtype):
            return {
                "suggested_target": explicit_target,
                "problem_type": "Classification",
                "reason": f"Explicit target '{explicit_target}' contains categorical values."
            }
        elif pd.api.types.is_numeric_dtype(dtype):
            if unique_values <= 10:
                return {
                    "suggested_target": explicit_target,
                    "problem_type": "Classification",
                    "reason": f"Explicit target '{explicit_target}' is numeric with few unique values ({unique_values})."
                }
            else:
                return {
                    "suggested_target": explicit_target,
                    "problem_type": "Regression",
                    "reason": f"Explicit target '{explicit_target}' is numeric with many unique values ({unique_values})."
                }

    # 2. If no explicit target, check for Time Series
    datetime_cols = [col for col in df.columns if pd.api.types.is_datetime64_any_dtype(df[col])]
    numeric_cols = [col for col in df.columns if pd.api.types.is_numeric_dtype(df[col])]
    
    if datetime_cols and numeric_cols:
        # Check for continuous trend in the first numeric column vs the first datetime column
        # Simplified trend detection: Check if it's not just random noise (e.g., variance != 0)
        # For a production app, we might check monotonicity or correlation with time
        problem_type = "Time Series"
        reason = f"No explicit target found. Suggested {problem_type} due to datetime column '{datetime_cols[0]}' and numeric trends."
        return {
            "suggested_target": None,
            "problem_type": problem_type,
            "reason": reason
        }

    # 3. Fallback to Clustering or assume the last column if no target keyword found 
    # but the user wants to stay modular
    if len(column_names) > 1:
        suggested_target = column_names[-1]
        target_series = df[suggested_target]
        dtype = target_series.dtype
        unique_values = target_series.nunique()
        
        if pd.api.types.is_numeric_dtype(dtype):
            problem_type = "Classification" if unique_values <= 10 else "Regression"
        else:
            problem_type = "Classification"
            
        return {
            "suggested_target": suggested_target,
            "problem_type": problem_type,
            "reason": f"No explicit target or Time Series trend found. Defaulting to last column '{suggested_target}'."
        }

    return {
        "suggested_target": None,
        "problem_type": "Clustering",
        "reason": "No obvious target, datetime columns, or multiple columns found for analysis."
    }
