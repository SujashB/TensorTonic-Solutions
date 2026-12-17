import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    n = len(x)
    mean = sum(x) / n
    preprocess = 0
    
    for i in range(n):
        preprocess += (x[i] - mean) * (x[i] - mean)

    variance = preprocess / (n-1)

    std_dev = np.sqrt(variance)

    return {"variance": variance, "standard_deviation": std_dev}