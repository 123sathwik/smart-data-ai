import pandas as pd
import numpy as np
import logging

logger = logging.getLogger("smartdata")

def detect_column_types(df: pd.DataFrame):
    """
    Step 1: Column Type Detection
    """
    metadata = {
        "numeric_columns": [],
        "categorical_columns": [],
        "datetime_columns": [],
        "id_columns": []
    }
    
    total_rows = len(df)
    
    for col in df.columns:
        # Check for ID columns (unique ratio > 0.8)
        unique_count = df[col].nunique()
        if unique_count / total_rows > 0.8:
            metadata["id_columns"].append(col)
            continue
            
        # Check for datetime
        if pd.api.types.is_datetime64_any_dtype(df[col]):
            metadata["datetime_columns"].append(col)
            continue
            
        # Try to parse string dates if not already datetime
        if df[col].dtype == 'object':
            try:
                pd.to_datetime(df[col], errors='raise')
                metadata["datetime_columns"].append(col)
                continue
            except:
                pass
                
        # Numeric detection
        if pd.api.types.is_numeric_dtype(df[col]):
            metadata["numeric_columns"].append(col)
        # Categorical detection (object with low cardinality)
        elif df[col].dtype == 'object' and unique_count < 20:
            metadata["categorical_columns"].append(col)
            
    return metadata

def score_kpis(df: pd.DataFrame, numeric_cols: list):
    """
    Step 2: KPI Scoring System
    Score importance based on variance, non-null %, and correlation.
    """
    scores = []
    
    for col in numeric_cols:
        # Variance score (normalized)
        std_dev = df[col].std()
        mean_val = df[col].mean()
        variance_score = std_dev / mean_val if mean_val != 0 else 0
        
        # Density score
        density_score = df[col].count() / len(df)
        
        # Total score
        total_score = (variance_score * 0.5) + (density_score * 0.5)
        scores.append((col, total_score))
        
    # Sort and take top 3
    scores.sort(key=lambda x: x[1], reverse=True)
    return [s[0] for s in scores[:3]]

def detect_relationships(df: pd.DataFrame):
    """
    Step 3: Relationship Detection
    Find strong correlations (> 0.6 or < -0.6).
    """
    relationships = []
    numeric_df = df.select_dtypes(include=[np.number])
    
    if numeric_df.shape[1] < 2:
        return []
        
    corr_matrix = numeric_df.corr()
    cols = corr_matrix.columns
    
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            corr_val = corr_matrix.iloc[i, j]
            if abs(corr_val) > 0.6:
                relationships.append({
                    "col1": cols[i],
                    "col2": cols[j],
                    "correlation": round(corr_val, 2),
                    "strength": "positive" if corr_val > 0 else "negative"
                })
                
    # Sort by strength and take top 3
    relationships.sort(key=lambda x: abs(x["correlation"]), reverse=True)
    return relationships[:3]

def recommend_charts(metadata: dict, relationships: list):
    """
    Step 4: Chart Recommendation Engine
    """
    recommendations = []
    
    num_cols = metadata["numeric_columns"]
    cat_cols = metadata["categorical_columns"]
    time_cols = metadata["datetime_columns"]
    
    # 1. Time-series trends
    if time_cols and num_cols:
        recommendations.append({
            "chart_type": "line",
            "x": time_cols[0],
            "y": num_cols[0],
            "title": f"Trend of {num_cols[0]} over time"
        })
        
    # 2. Categorical distributions
    for cat in cat_cols[:2]:
        if num_cols:
            recommendations.append({
                "chart_type": "bar",
                "x": cat,
                "y": num_cols[0],
                "title": f"{num_cols[0]} by {cat}"
            })
            
    # 3. Numeric relationships (Scatter)
    for rel in relationships[:1]:
        recommendations.append({
            "chart_type": "scatter",
            "x": rel["col1"],
            "y": rel["col2"],
            "title": f"Relationship: {rel['col1']} vs {rel['col2']}"
        })
        
    # 4. Distributions (Histogram)
    if num_cols:
        recommendations.append({
            "chart_type": "histogram",
            "x": num_cols[0],
            "title": f"Distribution of {num_cols[0]}"
        })
        
    return recommendations

def generate_summary(df: pd.DataFrame, metadata: dict, kpis: list, relationships: list):
    """
    Step 5: Executive Summary Generator
    """
    total_records = len(df)
    primary_kpi = kpis[0] if kpis else "N/A"
    
    strongest_rel = ""
    if relationships:
        r = relationships[0]
        strongest_rel = f"{r['col1']} and {r['col2']} show a strong {r['strength']} correlation ({r['correlation']})."
        
    most_freq_cat = ""
    if metadata["categorical_columns"]:
        cat = metadata["categorical_columns"][0]
        mode_val = df[cat].mode()[0]
        most_freq_cat = f"The most frequent {cat} is {mode_val}."
        
    completeness = round(df.notnull().mean().mean() * 100, 1)
    
    summary = f"This dataset contains {total_records} records with {completeness}% data completeness. "
    if primary_kpi != "N/A":
        summary += f"Critical focus identified on {primary_kpi}. "
    if strongest_rel:
        summary += strongest_rel + " "
    if most_freq_cat:
        summary += most_freq_cat
        
    return {
        "text": summary.strip(),
        "total_records": total_records,
        "completeness_score": completeness,
        "primary_metric": primary_kpi
    }

def analyze_dataset(df: pd.DataFrame):
    """
    Main entry point for Dashboard Intelligence (Phase 8).
    """
    try:
        # 1. Detect Types
        metadata = detect_column_types(df)
        
        # 2. Score KPIs
        top_numeric = score_kpis(df, metadata["numeric_columns"])
        
        # 3. Detect Relationships
        relationships = detect_relationships(df)
        
        # 4. Recommend Charts
        charts = recommend_charts(metadata, relationships)
        
        # 5. Generate Summary
        summary_data = generate_summary(df, metadata, top_numeric, relationships)
        
        return {
            "kpis": {
                "total_records": len(df),
                "top_numeric_columns": top_numeric,
                "primary_metric": summary_data["primary_metric"]
            },
            "recommended_charts": charts,
            "relationships": relationships,
            "executive_summary": summary_data["text"]
        }
    except Exception as e:
        logger.error(f"Intelligence Analysis Error: {str(e)}")
        return {
            "kpis": {"total_records": len(df), "top_numeric_columns": []},
            "recommended_charts": [],
            "relationships": [],
            "executive_summary": "Analysis failed due to an internal error."
        }
