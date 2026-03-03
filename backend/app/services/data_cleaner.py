import pandas as pd
import numpy as np
import re

def clean_dataset(df: pd.DataFrame):
    """
    Cleans the dataframe:
    - Removes duplicate rows
    - Standardizes column names
    - Fills missing values
    - Handles datetimes
    """
    report = {
        "duplicates_removed": 0,
        "missing_values_handled": {},
        "columns_cleaned": []
    }
    
    # 1. Remove duplicate rows
    initial_rows = len(df)
    df = df.drop_duplicates()
    report["duplicates_removed"] = initial_rows - len(df)
    
    # 2. Strip whitespace and standardize column names
    df.columns = [re.sub(r'\W+', '_', col.strip().lower()) for col in df.columns]
    report["columns_cleaned"] = df.columns.tolist()
    
    # 3. Detect and handle column types and missing values
    for col in df.columns:
        # Strip string whitespace if object
        if df[col].dtype == 'object':
            df[col] = df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)
            
            # Try to convert to datetime
            try:
                temp_date = pd.to_datetime(
                    df[col],
                    errors='coerce',
                    infer_datetime_format=True
                )
                if temp_date.notnull().sum() > 0.5 * len(df): # If > 50% are dates
                    df[col] = temp_date
            except:
                pass

        # Handle missing values
        missing_count = df[col].isnull().sum()
        if missing_count > 0:
            if pd.api.types.is_numeric_dtype(df[col]):
                median_val = df[col].median()
                df[col] = df[col].fillna(median_val)
                report["missing_values_handled"][col] = f"Filled {missing_count} missing with median: {median_val}"
            elif pd.api.types.is_datetime64_any_dtype(df[col]):
                mode_val = df[col].mode()
                if not mode_val.empty:
                    df[col] = df[col].fillna(mode_val[0])
                    report["missing_values_handled"][col] = f"Filled {missing_count} missing with mode date"
            else:
                mode_val = df[col].mode()
                if not mode_val.empty:
                    df[col] = df[col].fillna(mode_val[0])
                    report["missing_values_handled"][col] = f"Filled {missing_count} missing with mode: {mode_val[0]}"
                else:
                    df[col] = df[col].fillna("Unknown")
                    report["missing_values_handled"][col] = f"Filled {missing_count} missing with 'Unknown'"

    return df, report
