from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    mean = 0
    median = 0
    mode = 0
    x = sorted(x)
    n = len(x)

    counts = Counter(x)
    
    for i in range(n):
        mean += x[i]
        
    mode = min(k for k, c in counts.items() if c == max(counts.values()))

    if n % 2 == 1:
        median = x[n//2]
    else:
        median = (x[(n // 2) - 1] + x[(n // 2)]) / 2
        
    return {"mean": mean/n,"median": median, "mode": mode}
        