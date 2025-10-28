import pandas as pd

def scan_transactions(df: pd.DataFrame) -> pd.DataFrame:
    """
    Placeholder function for credit card fraud scanning.
    Replace with your ML model inference.
    Currently: adds a 'fraud_score' column with random values.
    """
    import numpy as np
    df = df.copy()
    df['fraud_score'] = np.random.rand(len(df))
    df['is_fraud'] = df['fraud_score'] > 0.8
    return df
