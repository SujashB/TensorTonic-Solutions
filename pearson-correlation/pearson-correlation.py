import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    # Write code here
    X = np.asarray(X,dtype=float)

    centered = X - X.mean(axis=0)
    
    N = X.shape[0]
    
    covariance = centered.T @ centered / (N-1)

    std_dev = np.sqrt(np.diag(covariance))

    return covariance / np.outer(std_dev, std_dev)

    

    
    
    
        
    
    