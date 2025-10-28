import pandas as pd

def scan_transactions(df: pd.DataFrame) -> pd.DataFrame:
    """
    Placeholder for debit card fraud scanning.
    """
    import numpy as np
    df = df.copy()
    df['fraud_score'] = np.random.rand(len(df))
    df['is_fraud'] = df['fraud_score'] > 0.85
    return df
