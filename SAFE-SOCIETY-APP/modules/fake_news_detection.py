def predict(text: str):
    """
    Placeholder fake-news classifier.
    Replace with a transformer model or other classifier.
    Returns (label, score) where label is 'fake' or 'real' and score is confidence.
    """
    import random
    score = random.random()
    label = "fake" if score > 0.6 else "real"
    return label, score
