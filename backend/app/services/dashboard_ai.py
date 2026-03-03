import pandas as pd


def generate_dashboard(profile, df: pd.DataFrame):

    dashboard = {
        "kpis": [],
        "charts": []
    }

    # ---------------- KPIs ----------------
    dashboard["kpis"].append({
        "title": "Total Records",
        "value": len(df)
    })

    for col in profile["numeric_columns"][:2]:
        dashboard["kpis"].append({
            "title": f"Average {col}",
            "value": round(float(df[col].mean()), 2)
        })

    # ---------------- SMART CHART AI ----------------

    # CATEGORY → BAR CHART
    for cat in profile["categorical_columns"][:2]:

        grouped = (
            df[cat]
            .value_counts()
            .reset_index()
        )
        # Handle different pandas versions for value_counts reset_index names
        grouped.columns = ["name", "value"]

        dashboard["charts"].append({
            "type": "bar",
            "title": f"{cat} Distribution",
            "data": grouped.to_dict(orient="records"),
            "xKey": "name",
            "yKey": "value"
        })

    # NUMERIC → HISTOGRAM STYLE
    for num in profile["numeric_columns"][:1]:

        hist = (
            df[num]
            .value_counts(bins=10)
            .reset_index()
        )

        hist.columns = ["range", "count"]
        # Convert Interval objects to strings for JSON serialization
        hist["range"] = hist["range"].astype(str)

        dashboard["charts"].append({
            "type": "bar",
            "title": f"{num} Distribution",
            "data": hist.to_dict(orient="records"),
            "xKey": "range",
            "yKey": "count"
        })

    return dashboard
