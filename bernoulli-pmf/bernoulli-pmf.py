import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    pmf_arr = []
    n = len(x)
    
    for i in range(n):
        if x[i] == 0:
            pmf_arr.append(1-p)
        else:
            pmf_arr.append(p)

    mean = p

    variance = p * (1-p)

    return {"pmf": pmf_arr, "mean": mean, "variance": variance}