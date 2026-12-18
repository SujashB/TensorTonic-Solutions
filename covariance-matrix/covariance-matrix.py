import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.asarray(X)
    x_centered = []
    N = len(X)
    mean = X.mean(axis=0)
    
    for i in range(N):
        x_centered.append(X[i] - mean)

    sigma = (np.transpose(x_centered) @ x_centered) / (N - 1)

    return np.asarray(sigma)

    