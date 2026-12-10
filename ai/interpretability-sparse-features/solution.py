import itertools
import math


def subset_fidelity(
    predict, sample: list[float], mask_values: list[float], maximum_features: int, tolerance: float = 0.0
) -> tuple[tuple[int, ...], float]:
    if len(sample) != len(mask_values):
        raise ValueError("sample and mask_values must have equal length")
    if maximum_features < 0:
        raise ValueError("maximum_features must be non-negative")
    if tolerance < 0:
        raise ValueError("tolerance must be non-negative")
    original = predict(sample)
    best_subset: tuple[int, ...] = ()
    best_error = float("inf")
    for size in range(min(maximum_features, len(sample)) + 1):
        size_best_subset = None
        size_best_error = float("inf")
        for subset in itertools.combinations(range(len(sample)), size):
            retained = set(subset)
            perturbed = [value if index in retained else mask_values[index] for index, value in enumerate(sample)]
            error = abs(predict(perturbed) - original)
            if error < size_best_error:
                size_best_error = error
                size_best_subset = subset
        if size_best_error <= tolerance:
            return size_best_subset, size_best_error
        if size_best_error < best_error:
            best_error = size_best_error
            best_subset = size_best_subset
    return best_subset, best_error


def feature_ablation_curve(predict, sample: list[float], mask_values: list[float]) -> list[tuple[int, float]]:
    if len(sample) != len(mask_values):
        raise ValueError("sample and mask_values must have equal length")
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


def shapley_values(predict, sample: list[float], baseline: list[float]) -> list[float]:
    """Compute exact model-agnostic Shapley attributions for a small feature vector."""
    if len(sample) != len(baseline):
        raise ValueError("sample and baseline must have equal length")
    feature_count = len(sample)
    if feature_count == 0:
        return []
    factorial = [math.factorial(value) for value in range(feature_count + 1)]
    denominator = factorial[feature_count]
    attributions = []
    for feature in range(feature_count):
        others = [index for index in range(feature_count) if index != feature]
        attribution = 0.0
        for size in range(feature_count):
            weight = factorial[size] * factorial[feature_count - size - 1] / denominator
            for subset in itertools.combinations(others, size):
                present = set(subset)
                without_feature = [
                    sample[index] if index in present else baseline[index] for index in range(feature_count)
                ]
                with_feature = without_feature[:]
                with_feature[feature] = sample[feature]
                attribution += weight * (predict(with_feature) - predict(without_feature))
        attributions.append(attribution)
    return attributions


def sparse_explanation(predict, sample: list[float], baseline: list[float], maximum_features: int) -> dict:
    """Keep the largest exact Shapley contributions and report omitted attribution."""
    if maximum_features < 0:
        raise ValueError("maximum_features must be non-negative")
    attributions = shapley_values(predict, sample, baseline)
    selected = sorted(range(len(sample)), key=lambda index: abs(attributions[index]), reverse=True)
    selected = selected[:maximum_features]
    kept = [{"feature": index, "contribution": attributions[index]} for index in selected]
    omitted_sum = sum(value for index, value in enumerate(attributions) if index not in selected)
    residual = predict(sample) - predict(baseline) - sum(item["contribution"] for item in kept)
    return {"contributions": kept, "omitted_contribution": omitted_sum, "residual": residual}
