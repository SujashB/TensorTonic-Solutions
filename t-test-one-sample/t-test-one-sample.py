import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    # Write code here
    std_dev = 0

    mean = np.mean(x)

    n = len(x)
    
    for i in range(n):
        std_dev += (x[i] - mean) * (x[i] - mean)

    std_dev = std_dev / (n - 1)

    std_dev = np.sqrt(std_dev)

    t = (mean - mu0) / (std_dev / np.sqrt(n))

    return t