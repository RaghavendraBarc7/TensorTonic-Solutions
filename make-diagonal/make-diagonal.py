import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    # Write code here
    values = np.asarray(v)
    print(values)
    matrix = np.zeros((values.size, values.size), dtype = values.dtype)
    print(matrix)
    indices = np.arange(values.size)
    print(indices)
    matrix[indices, indices] = values
    print(matrix)
    return matrix