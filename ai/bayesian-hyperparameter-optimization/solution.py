import random


def upper_confidence_bound(mean: float, uncertainty: float, beta: float = 2.0) -> float:
    return mean + beta*uncertainty


def expected_improvement(best: float, mean: float, uncertainty: float) -> float:
    if uncertainty <= 1e-12:
        return 0.0
    from math import erf, sqrt
    improvement = best-mean
    z = improvement/uncertainty
    return improvement*(0.5*(1.0+erf(z/sqrt(2.0)))) + uncertainty/(sqrt(2*3.141592653589793))*__import__('math').exp(-z*z/2)


def random_search(objective, bounds: list[tuple[float, float]], evaluations: int, seed: int = 0) -> tuple[list[float], float]:
    randomizer = random.Random(seed)
    best_point = bounds[0][0:1]
    best_value = float('-inf')
    for _ in range(evaluations):
        point = [randomizer.uniform(low, high) for low, high in bounds]
        value = objective(point)
        if value > best_value:
            best_value = value
            best_point = point
    return best_point, best_value
