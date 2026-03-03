import logging

logger = logging.getLogger("smartdata")

def plan_visualizations(profile: dict):
    """
    Heuristic-based AI engine to plan the dashboard layout with explicit SQL queries.
    """
    components = []
    
    # 1. Primary KPIs
    # Always include total row count
    components.append({
        "id": "kpi_total_records",
        "type": "kpi",
        "title": "Total Records",
        "query": "SELECT COUNT(*) FROM dataset",
        "description": "Total number of observations in the dataset."
    })
    
    # KPIs for top metrics
    for metric in profile["metrics"][:2]:
        components.append({
            "id": f"kpi_avg_{metric}",
            "type": "kpi",
            "title": f"Average {metric.replace('_', ' ').capitalize()}",
            "query": f"SELECT AVG({metric}) FROM dataset",
            "description": f"Mean value for {metric} across all records."
        })
        
    # 2. Trends (Line Charts)
    if profile["time_columns"] and profile["metrics"]:
        time_col = profile["time_columns"][0]
        metric_col = profile["metrics"][0]
        components.append({
            "id": "trend_main",
            "type": "line_chart",
            "title": f"{metric_col.replace('_', ' ').capitalize()} Over Time",
            "query": f"SELECT {time_col}, AVG({metric_col}) FROM dataset GROUP BY {time_col} ORDER BY {time_col} ASC",
            "description": f"Analysis of how {metric_col} evolves chronologically."
        })
        
    # 3. Categorical Analysis (Bar Charts)
    for dim in profile["dimensions"][:2]:
        components.append({
            "id": f"bar_{dim}",
            "type": "bar_chart",
            "title": f"Count by {dim.replace('_', ' ').capitalize()}",
            "query": f"SELECT {dim}, COUNT(*) FROM dataset GROUP BY {dim} ORDER BY COUNT(*) DESC LIMIT 10",
            "description": f"Distribution of records across the top 10 {dim} categories."
        })
        
    # 4. Metric Comparison (Bar Charts)
    if len(profile["metrics"]) >= 1 and len(profile["dimensions"]) >= 1:
        dim = profile["dimensions"][0]
        m1 = profile["metrics"][0]
        components.append({
            "id": "bar_grouped",
            "type": "bar_chart",
            "title": f"Average {m1} by {dim}",
            "query": f"SELECT {dim}, AVG({m1}) FROM dataset GROUP BY {dim} ORDER BY AVG({m1}) DESC",
            "description": f"Direct comparison of {m1} performance across {dim} segments."
        })
        
    plan = {
        "dashboard_title": "Healthcare Perspective Dashboard" if "admission" in str(profile) else "Enterprise Analytics Overview",
        "summary": "This dashboard provides an autonomous oversight of core metrics and dimensional distributions detected in your dataset.",
        "layout": components,
        "metadata": {
            "component_count": len(components),
            "profiling_summary": {
                "metrics": profile["metrics"],
                "dimensions": profile["dimensions"],
                "time_columns": profile["time_columns"]
            }
        }
    }
    
    logger.info(f"V8 Dashboard plan generated with {len(components)} components.")
    return plan
