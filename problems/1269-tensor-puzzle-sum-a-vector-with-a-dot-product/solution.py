import numpy as np

def vector_sum(a: np.ndarray):
    """Sum elements of 1-D array a without np.sum / loops."""
    a = np.asarray(a)
    ones = np.arange(a.shape[0], dtype=np.float64) * 0 + 1.0
    return np.dot(a, ones)
    
