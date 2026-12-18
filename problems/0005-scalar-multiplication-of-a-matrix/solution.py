def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:

    return [[scalar*j for j in i] for i in matrix]