import pandas as pd


def profile_dataset(df: pd.DataFrame):

    profile = {
        "total_rows": len(df),
        "columns": [],
        "numeric_columns": [],
        "categorical_columns": [],
        "date_columns": []
    }

    for col in df.columns:

        dtype = str(df[col].dtype)

        column_info = {
            "name": col,
            "dtype": dtype,
            "nulls": int(df[col].isnull().sum()),
            "unique": int(df[col].nunique())
        }

        profile["columns"].append(column_info)

        if "int" in dtype or "float" in dtype:
            profile["numeric_columns"].append(col)

        elif "object" in dtype:
            profile["categorical_columns"].append(col)

        elif "datetime" in dtype:
            profile["date_columns"].append(col)

    return profile
