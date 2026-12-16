import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    m,n = len(A), len(A[0]) 
    
    output = np.zeros((n, m))
    
    for i in range(m):
        for j in range(n):
            output[j][i] = A[i][j]

    return output
