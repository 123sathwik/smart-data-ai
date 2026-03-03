import pandas as pd
import numpy as np

def answer_question(df: pd.DataFrame, question: str):
    """
    Rule-based chatbot to answer questions about the dataset.
    """
    q_lower = question.lower()
    
    # Categorical and Numeric column detection
    cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    # Keyword: Why / Reason / Cause
    if any(word in q_lower for word in ["why", "reason", "cause"]):
        # Look for 'outcome' or common target names
        potential_targets = ['outcome', 'target', 'label', 'class']
        target_col = next((col for col in df.columns if col.lower() in potential_targets), None)
        
        if target_col:
            counts = df[target_col].value_counts()
            if not counts.empty:
                most_freq = counts.index[0]
                least_freq = counts.index[-1]
                answer = f"Based on the '{target_col}' column, the most frequent occurrence is '{most_freq}' ({counts.iloc[0]} rows), while the least frequent is '{least_freq}' ({counts.iloc[-1]} rows)."
                return {
                    "answer": answer,
                    "supporting_stats": {
                        "target_column": target_col,
                        "value_counts": counts.to_dict()
                    }
                }
        return {
            "answer": "I couldn't find a clear 'outcome' or 'target' column to explain the 'why'. However, your dataset has columns like: " + ", ".join(df.columns[:5]),
            "supporting_stats": {"columns": df.columns.tolist()}
        }

    # Keyword: Average / Mean
    if any(word in q_lower for word in ["average", "mean"]):
        if num_cols:
            means = df[num_cols].mean().to_dict()
            col_list = ", ".join([f"{k}: {v:.2f}" for k, v in list(means.items())[:5]])
            return {
                "answer": f"The averages for the numeric columns are as follows: {col_list}",
                "supporting_stats": {"means": means}
            }
        return {"answer": "There are no numeric columns to calculate an average.", "supporting_stats": {}}

    # Keyword: Top / Most
    if any(word in q_lower for word in ["top", "most"]):
        tops = {}
        for col in cat_cols:
            tops[col] = df[col].mode()[0] if not df[col].mode().empty else "N/A"
        
        if tops:
            tops_str = ", ".join([f"'{k}': {v}" for k, v in list(tops.items())[:5]])
            return {
                "answer": f"The most common categories are: {tops_str}",
                "supporting_stats": {"top_categories": tops}
            }
        return {"answer": "No categorical columns found to determine 'top' values.", "supporting_stats": {}}

    # Default: Dataset Summary
    desc = df.describe(include='all').to_dict()
    return {
        "answer": f"Your dataset has {len(df)} rows and {len(df.columns)} columns. Key columns include: {', '.join(df.columns.tolist())}.",
        "supporting_stats": {
            "row_count": len(df),
            "column_count": len(df.columns),
            "columns": df.columns.tolist()
        }
    }
