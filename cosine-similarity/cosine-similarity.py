import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    total = 0.0

    for x,y in zip(a,b):
        total += x * y

    euc_norm = np.linalg.norm(a) * np.linalg.norm(b)

    if euc_norm == 0.0:
        return 0
        
    return total / euc_norm