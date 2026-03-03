import pandas as pd

def normalize_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardizes the dataframe for consistent analytical processing.
    - Strips and lowercases column names.
    - Normalizes common categorical columns to lowercase.
    - Safely casts dates and numeric fields.
    """
    
    # 1. Standardize column names (Lowercase & Strip)
    df.columns = df.columns.str.strip().str.lower()

    # 2. Normalize categorical columns (Standard keywords)
    categorical_cols = ["gender", "diagnosis", "department", "outcome", "readmitted", "medicine"]

    for col in categorical_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.lower()

    # 3. Convert dates safely
    date_cols = ["admission_date", "discharge_date", "date", "timestamp"]
    for col in date_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    # 4. Ensure numeric types for calculation-heavy fields
    numeric_cols = ["age", "bmi", "glucose_level", "treatment_cost", "blood_pressure", "heart_rate"]

    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    return df
