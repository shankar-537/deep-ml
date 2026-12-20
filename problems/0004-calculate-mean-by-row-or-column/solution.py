import numpy as np


def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    arr = np.asarray(matrix, dtype=float)
    if mode == "row":
        means = arr.mean(axis=1)
    elif mode == "column":
        means = arr.mean(axis=0)
    else:
        raise ValueError("mode must be 'row' or 'column'")
    return means.tolist()