import math
import random
from numbers import Real
from typing import Callable


def _finite_number(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be a real number")
    numeric = float(value)
    if not math.isfinite(numeric):
        raise ValueError(f"{name} must be finite")
    return numeric


def upper_confidence_bound(mean: float, uncertainty: float, beta: float = 2.0) -> float:
    mean = _finite_number(mean, "mean")
    uncertainty = _finite_number(uncertainty, "uncertainty")
    beta = _finite_number(beta, "beta")
    if uncertainty < 0.0 or beta < 0.0:
        raise ValueError("uncertainty and beta must be non-negative")
    return mean + beta * uncertainty


def expected_improvement(best: float, mean: float, uncertainty: float) -> float:
    best = _finite_number(best, "best")
    mean = _finite_number(mean, "mean")
    uncertainty = _finite_number(uncertainty, "uncertainty")
    if uncertainty < 0.0:
        raise ValueError("uncertainty must be non-negative")
    if uncertainty <= 1e-12:
        return 0.0
    improvement = mean - best
    z = improvement / uncertainty
    return improvement * 0.5 * (1.0 + math.erf(z / math.sqrt(2.0))) + uncertainty / math.sqrt(2 * math.pi) * math.exp(
        -z * z / 2
    )


def random_search(
    objective: Callable[[list[float]], Real],
    bounds: list[tuple[float, float]],
    evaluations: int,
    seed: int = 0,
) -> tuple[list[float], float]:
    if not callable(objective):
        raise TypeError("objective must be callable")
    if isinstance(evaluations, bool) or not isinstance(evaluations, int) or evaluations <= 0:
        raise ValueError("evaluations must be a positive integer")
    if not bounds:
        raise ValueError("bounds must not be empty")
    validated_bounds = []
    for index, bound in enumerate(bounds):
        if len(bound) != 2:
            raise ValueError(f"bounds[{index}] must contain a lower and upper limit")
        low = _finite_number(bound[0], f"bounds[{index}][0]")
        high = _finite_number(bound[1], f"bounds[{index}][1]")
        if low > high:
            raise ValueError(f"bounds[{index}] lower limit must not exceed its upper limit")
        validated_bounds.append((low, high))

    randomizer = random.Random(seed)
    best_point: list[float] = []
    best_value = float("-inf")
    for _ in range(evaluations):
        point = [randomizer.uniform(low, high) for low, high in validated_bounds]
        value = _finite_number(objective(point), "objective result")
        if value > best_value:
            best_value = value
            best_point = point
    return best_point, best_value
