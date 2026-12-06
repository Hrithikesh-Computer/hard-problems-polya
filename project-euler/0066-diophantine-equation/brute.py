import math


def brute(limit: int = 100) -> tuple[int, int]:
    best_d = best_x = 0
    for d in range(2, limit + 1):
        if math.isqrt(d) ** 2 == d:
            continue
        y = 1
        while True:
            value = 1 + d * y * y
            x = math.isqrt(value)
            if x * x == value:
                if x > best_x:
                    best_d, best_x = d, x
                break
            y += 1
    return best_d, best_x
