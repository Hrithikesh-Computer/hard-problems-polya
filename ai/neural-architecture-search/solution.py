import math
from numbers import Real


def _validate_model(model: dict) -> None:
    if "accuracy" not in model or "cost" not in model:
        raise ValueError("each model must provide accuracy and cost")
    accuracy = model["accuracy"]
    cost = model["cost"]
    if (
        isinstance(accuracy, bool)
        or not isinstance(accuracy, Real)
        or isinstance(cost, bool)
        or not isinstance(cost, Real)
    ):
        raise TypeError("model accuracy and cost must be real numbers")
    accuracy = float(accuracy)
    cost = float(cost)
    if not math.isfinite(accuracy) or not math.isfinite(cost):
        raise ValueError("model accuracy and cost must be finite")
    if not 0.0 <= accuracy <= 1.0 or cost < 0.0:
        raise ValueError("accuracy must be in [0, 1] and cost must be non-negative")


def pareto_frontier(models: list[dict]) -> list[dict]:
    """Return models not dominated by higher accuracy and lower cost."""
    for model in models:
        _validate_model(model)
    frontier = []
    for candidate in models:
        dominated = any(
            other["accuracy"] >= candidate["accuracy"]
            and other["cost"] <= candidate["cost"]
            and (other["accuracy"] > candidate["accuracy"] or other["cost"] < candidate["cost"])
            for other in models
        )
        if not dominated:
            frontier.append(candidate)
    return frontier


def architecture_budget(operation_sizes: list[int], max_parameters: int) -> list[list[int]]:
    if isinstance(max_parameters, bool) or not isinstance(max_parameters, int) or max_parameters < 0:
        raise ValueError("max_parameters must be a non-negative integer")
    architectures: list[list[int]] = [[]]
    for size in operation_sizes:
        if isinstance(size, bool) or not isinstance(size, int) or size < 0:
            raise ValueError("operation sizes must be non-negative integers")
        next_architectures = architectures[:]
        for prefix in architectures:
            candidate = prefix + [size]
            if sum(candidate) <= max_parameters:
                next_architectures.append(candidate)
        architectures = next_architectures
    return architectures


def normalized_objective(accuracy: float, cost: float, accuracy_weight: float = 0.7) -> float:
    values = (accuracy, cost, accuracy_weight)
    if any(isinstance(value, bool) or not isinstance(value, Real) for value in values):
        raise TypeError("accuracy, cost, and accuracy_weight must be real numbers")
    if not all(math.isfinite(value) for value in values):
        raise ValueError("accuracy, cost, and accuracy_weight must be finite")
    if not 0.0 <= accuracy <= 1.0 or cost < 0.0 or not 0.0 <= accuracy_weight <= 1.0:
        raise ValueError("accuracy and accuracy_weight must be in [0, 1], and cost must be non-negative")
    return accuracy_weight * accuracy - (1.0 - accuracy_weight) * cost
