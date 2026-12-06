import random


def monte_carlo(
    left: int, right: int, start: int, p_right: float, trials: int = 100000, seed: int = 0
) -> tuple[float, float]:
    rng = random.Random(seed)
    left_hits = 0
    total_time = 0
    for _ in range(trials):
        state = start
        elapsed = 0
        while left < state < right:
            state += 1 if rng.random() < p_right else -1
            elapsed += 1
        left_hits += state == left
        total_time += elapsed
    return left_hits / trials, total_time / trials
