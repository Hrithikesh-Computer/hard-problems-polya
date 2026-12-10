import math


def forcing_sine(x: float) -> float:
    return math.pi * math.pi * math.sin(math.pi * x)


def poisson_matrix(n: int) -> list[list[float]]:
    if n < 1:
        raise ValueError("n must be positive")
    matrix = [[0.0] * n for _ in range(n)]
    for i in range(n):
        matrix[i][i] = 2.0
        if i:
            matrix[i][i - 1] = -1.0
        if i + 1 < n:
            matrix[i][i + 1] = -1.0
    return matrix


def jacobi(matrix: list[list[float]], rhs: list[float], initial: list[float], iterations: int) -> list[float]:
    n = len(rhs)
    if len(matrix) != n or len(initial) != n or any(len(row) != n for row in matrix):
        raise ValueError("matrix, rhs, and initial vector dimensions must match")
    if iterations < 0:
        raise ValueError("iterations must be non-negative")
    if any(matrix[i][i] == 0 for i in range(n)):
        raise ValueError("matrix diagonal entries must be non-zero")
    x = initial[:]
    for _ in range(iterations):
        next_x = [0.0] * n
        for i in range(n):
            sigma = sum(matrix[i][j] * x[j] for j in range(n) if j != i)
            next_x[i] = (rhs[i] - sigma) / matrix[i][i]
        x = next_x
    return x


def residual(matrix: list[list[float]], rhs: list[float], x: list[float]) -> float:
    n = len(rhs)
    if len(matrix) != n or len(x) != n or any(len(row) != n for row in matrix):
        raise ValueError("matrix, rhs, and solution vector dimensions must match")
    values = [sum(row[j] * x[j] for j in range(len(x))) - rhs[i] for i, row in enumerate(matrix)]
    return math.sqrt(sum(value * value for value in values))


def exact_sine(x: float) -> float:
    return math.sin(math.pi * x)
