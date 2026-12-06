import math
import random


def upper_confidence_bound(mean: float, uncertainty: float, beta: float = 2.0) -> float:
    return mean + beta * uncertainty


def expected_improvement(best: float, mean: float, uncertainty: float) -> float:
    if uncertainty <= 1e-12:
        return 0.0
    improvement = mean - best
    z = improvement / uncertainty
    return improvement * 0.5 * (1.0 + math.erf(z / math.sqrt(2.0))) + uncertainty / math.sqrt(2 * math.pi) * math.exp(
        -z * z / 2
    )


def random_search(
    objective, bounds: list[tuple[float, float]], evaluations: int, seed: int = 0
) -> tuple[list[float], float]:
    if not bounds:
        return [], objective([])
    if evaluations <= 0:
        raise ValueError("evaluations must be positive")
    randomizer = random.Random(seed)
    best_point: list[float] = []
    best_value = float("-inf")
    for _ in range(evaluations):
        point = [randomizer.uniform(low, high) for low, high in bounds]
        value = objective(point)
        if value > best_value:
            best_value = value
            best_point = point
    return best_point, best_value
