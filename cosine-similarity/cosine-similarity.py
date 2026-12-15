import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    total = 0.0
    squares_x = 0
    squares_y = 0
    
    for x,y in zip(a,b):
        total += x * y
        squares_x += x * x
        squares_y += y * y
        
    euc_norm = (math.sqrt(squares_x) * math.sqrt(squares_y))

    if euc_norm == 0.0:
        return 0
        
    return total / euc_norm