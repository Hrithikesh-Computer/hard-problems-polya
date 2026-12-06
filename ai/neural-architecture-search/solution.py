def pareto_frontier(models: list[dict]) -> list[dict]:
    """Return models not dominated by higher accuracy and lower cost."""
    frontier = []
    for candidate in models:
        dominated = False
        for other in models:
            if (other['accuracy'] >= candidate['accuracy'] and other['cost'] <= candidate['cost']
                and (other['accuracy'] > candidate['accuracy'] or other['cost'] < candidate['cost'])):
                dominated = True
                break
        if not dominated:
            frontier.append(candidate)
    return frontier


def architecture_budget(operation_sizes: list[int], max_parameters: int) -> list[list[int]]:
    combinations: list[list[int]] = [[]]
    for size in operation_sizes:
        combinations = [prefix+[size] for prefix in combinations if sum(prefix+[size]) <= max_parameters]
    return combinations
