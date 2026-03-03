FORBIDDEN_KEYWORDS = [
    "drop", "delete", "truncate", "update", "insert",
    "alter", "create", "shutdown", "grant", "revoke",
    ";", "--", "xp_cmdshell"
]

def is_safe_query(question: str):
    """
    Checks if a natural language query contains potentially destructive SQL keywords 
     or common injection patterns.
    """
    lower_q = question.lower()
    for word in FORBIDDEN_KEYWORDS:
        if word in lower_q:
            return False
    return True
