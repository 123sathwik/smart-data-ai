import pandas as pd
import numpy as np
import logging

logger = logging.getLogger("smartdata")

def profile_dataset(file_path: str):
    """
    Profiles the dataset to identify metrics, dimensions, and time columns.
    """
    try:
        df = pd.read_csv(file_path)
        row_count = len(df)
        
        profile = {
            "row_count": row_count,
            "columns": [],
            "metrics": [],
            "dimensions": [],
            "time_columns": []
        }
        
        for col in df.columns:
            dtype = str(df[col].dtype)
            unique_ratio = df[col].nunique() / row_count if row_count > 0 else 1
            
            col_info = {
                "name": col,
                "type": dtype,
                "unique_count": int(df[col].nunique())
            }
            profile["columns"].append(col_info)
            
            # 1. Detect Time Columns
            if "date" in col.lower() or "time" in col.lower() or "admission" in col.lower():
                try:
                    pd.to_datetime(df[col].head(10))
                    profile["time_columns"].append(col)
                except:
                    pass
            
            # 2. Detect Metrics (Numeric)
            if np.issubdtype(df[col].dtype, np.number):
                # Avoid binary flags as primary metrics unless there's nothing else
                if df[col].nunique() > 2:
                    profile["metrics"].append(col)
                    
            # 3. Detect Dimensions (Categorical)
            # Conditions: object type OR low unique ratio
            if dtype == "object" or unique_ratio < 0.05:
                # Avoid ID columns
                if "id" not in col.lower() and col not in profile["time_columns"]:
                    profile["dimensions"].append(col)
                    
        logger.info(f"Dataset profiled: {len(profile['columns'])} columns detected.")
        return profile
        
    except Exception as e:
        logger.error(f"Profiling error: {str(e)}")
        raise e
