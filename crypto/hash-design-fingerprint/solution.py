import math


def collision_probability(n: int, output_values: int) -> float:
    if n < 0:
        raise ValueError("n must be non-negative")
    if output_values <= 0:
        raise ValueError("output_values must be positive")
    if n <= 1:
        return 0.0
    return 1.0 - math.exp(-n * (n - 1) / (2 * output_values))


def count_collisions(items: list[int], modulus: int) -> int:
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    buckets: set[int] = set()
    collisions = 0
    for item in items:
        fingerprint = item % modulus
        if fingerprint in buckets:
            collisions += 1
        buckets.add(fingerprint)
    return collisions
