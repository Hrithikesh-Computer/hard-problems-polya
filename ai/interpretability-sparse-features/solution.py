import itertools


def subset_fidelity(
    predict, sample: list[float], mask_values: list[float], maximum_features: int
) -> tuple[tuple[int, ...], float]:
    if len(sample) != len(mask_values):
        raise ValueError("sample and mask_values must have equal length")
    if maximum_features < 0:
        raise ValueError("maximum_features must be non-negative")
    original = predict(sample)
    best_subset: tuple[int, ...] = ()
    best_error = float("inf")
    for size in range(min(maximum_features, len(sample)) + 1):
        for subset in itertools.combinations(range(len(sample)), size):
            perturbed = sample[:]
            for index in subset:
                perturbed[index] = mask_values[index]
            error = abs(predict(perturbed) - original)
            if error < best_error:
                best_error = error
                best_subset = subset
    return best_subset, best_error


def feature_ablation_curve(predict, sample: list[float], mask_values: list[float]) -> list[tuple[int, float]]:
    original = predict(sample)
    curve = []
    for size in range(len(sample) + 1):
        worst_error = 0.0
        for subset in itertools.combinations(range(len(sample)), size):
            perturbed = sample[:]
            for index in subset:
                perturbed[index] = mask_values[index]
            worst_error = max(worst_error, abs(predict(perturbed) - original))
        curve.append((size, worst_error))
    return curve
