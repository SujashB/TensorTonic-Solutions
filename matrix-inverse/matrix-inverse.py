import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    # Write code here
    A = np.array(A, dtype=float)
    n = A.shape[0]

    augmented = np.hstack((A, np.eye(n)))

    for col in range(n):

        pivot_row = col + np.argmax(
            np.abs(augmented[col:, col])
        )

        if augmented[pivot_row, col] == 0:
            return None

        augmented[[col, pivot_row]] = augmented[[pivot_row, col]]

        pivot = augmented[col, col]

        augmented[col] /= pivot

        for row in range(n):
            if row == col:
                continue

            factor = augmented[row, col]

            augmented[row] -= factor * augmented[col]

    return augmented[:, n:]
    