def classify_intent(question: str):
    """
    Classifies the analytical intent of a user's natural language question.
    """
    q = question.lower()

    if "trend" in q or "monthly" in q or "yearly" in q or "over time" in q:
        return "time_series"

    if "rate" in q or "average" in q or "kpi" in q or "mean" in q:
        return "aggregation"

    if "compare" in q or "vs" in q or "versus" in q:
        return "comparison"

    if "count" in q or "how many" in q or "total" in q:
        return "count"

    return "general"
