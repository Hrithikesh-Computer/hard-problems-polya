def pareto_frontier(models: list[dict]) -> list[dict]:
    """Return models not dominated by higher accuracy and lower cost."""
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
    architectures: list[list[int]] = [[]]
    for size in operation_sizes:
        if size < 0:
            raise ValueError("operation sizes must be non-negative")
        next_architectures = architectures[:]
        for prefix in architectures:
            candidate = prefix + [size]
            if sum(candidate) <= max_parameters:
                next_architectures.append(candidate)
        architectures = next_architectures
    return architectures


def normalized_objective(accuracy: float, cost: float, accuracy_weight: float = 0.7) -> float:
    if cost < 0:
        raise ValueError("cost must be non-negative")
    return accuracy_weight * accuracy - (1.0 - accuracy_weight) * cost
