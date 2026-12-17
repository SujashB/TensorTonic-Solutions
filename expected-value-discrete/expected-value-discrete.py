import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    n = len(x)
    expected_prob = 0
    
    for i in range(n):
        expected_prob += x[i] * p[i] 

    return expected_prob
        