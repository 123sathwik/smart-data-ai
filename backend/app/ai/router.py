def route_query(question: str) -> str:
    """
    Intelligently routes the natural language question to the most appropriate engine.
    Returns one of: 'sql_chart', 'ml', 'sql', 'llm'
    """
    q_lower = question.lower()
    
    # 1. Prediction / ML Routing
    if any(word in q_lower for word in ["predict", "likelihood", "probability", "forecast"]):
        return "ml"
    
    # 2. SQL Chart / Trend Routing
    if any(word in q_lower for word in ["trend", "over time", "growth", "daily", "monthly", "yearly"]):
        return "sql_chart"
    
    # 3. LLM Explanatory Routing
    if any(word in q_lower for word in ["why", "explain", "reason"]):
        return "llm"
    
    # 4. SQL Quantitative Routing
    if any(word in q_lower for word in ["how many", "count", "average", "sum", "total"]):
        return "sql"
        
    # Default is SQL (General query)
    return "sql"
