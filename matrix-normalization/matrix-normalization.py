import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    matrix = np.asarray(matrix, dtype=float)
    norm = 0
    
    if norm_type == "l1":
        norm = np.sum(abs(matrix), axis=axis, keepdims=True)
        
    elif norm_type == "l2":
        norm = np.sum(matrix * matrix, axis=axis, keepdims=True)
        norm = np.sqrt(norm)
        
    else:
        norm = np.max(abs(matrix), axis=axis, keepdims=True)

    safe_norm = np.where(norm == 0, 1.0, norm)
    
    return matrix/safe_norm
        
        
        
        