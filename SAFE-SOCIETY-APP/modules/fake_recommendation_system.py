def recommend(user_text: str):
    """
    Placeholder fake recommendation logic.
    Replace with collaborative filtering or content-based recommender.
    """
    if not user_text:
        return ["No input provided — give user preferences."]
    # simple mock recommendations
    return [
        {"item": "Verify User Identity", "reason": "High-risk pattern detected"},
        {"item": "Flag Transaction Review", "reason": "Unusual purchase amount"},
        {"item": "Notify Admin", "reason": "Multiple failed attempts"}
    ]
