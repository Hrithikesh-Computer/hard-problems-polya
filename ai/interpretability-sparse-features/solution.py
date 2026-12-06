import itertools


def subset_fidelity(predict, sample: list[float], mask_values: list[float], maximum_features: int) -> tuple[tuple[int, ...], float]:
    original = predict(sample)
    best_subset: tuple[int, ...] = ()
    best_error = float('inf')
    for size in range(min(maximum_features, len(sample))+1):
        for subset in itertools.combinations(range(len(sample)), size):
            perturbed = sample[:]
            for index in subset:
                perturbed[index] = mask_values[index]
            error = abs(predict(perturbed)-original)
            if error < best_error:
                best_error = error
                best_subset = subset
    return best_subset, best_error
