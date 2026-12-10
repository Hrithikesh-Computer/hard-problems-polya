import math


def minimal_pell_x(d: int) -> int:
    if isinstance(d, bool) or not isinstance(d, int) or d <= 0:
        raise ValueError("d must be a positive integer")
    if math.isqrt(d) ** 2 == d:
        return 0
    a0 = math.isqrt(d)
    m, denom, a = 0, 1, a0
    p0, p1 = 0, 1
    q0, q1 = 1, 0
    while True:
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
        if p1 * p1 - d * q1 * q1 == 1:
            return p1
        m = denom * a - m
        denom = (d - m * m) // denom
        a = (a0 + m) // denom


def answer(limit: int = 1000) -> tuple[int, int]:
    best_d = best_x = 0
    for d in range(2, limit + 1):
        x = minimal_pell_x(d)
        if x > best_x:
            best_d, best_x = d, x
    return best_d, best_x
