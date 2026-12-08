import math
from itertools import product


def box_brute_force(
    image: list[float],
    epsilon: float,
    predict,
    candidate_values: tuple[float, ...] = (0.0, 0.5, 1.0),
):
    """Dense candidate search for very small binary inputs.

    This is a reference checker, so it intentionally enumerates candidates.
    candidate_values are offsets in multiples of epsilon. By default only
    positive offsets are represented, but callers can pass (-1.0, 0.0, 1.0).
    """
    if not callable(predict):
        raise TypeError("predict must be callable")
    if not image:
        raise ValueError("image must not be empty")
    if not math.isfinite(epsilon) or epsilon < 0:
        raise ValueError("epsilon must be finite and non-negative")
    if any(not math.isfinite(float(value)) for value in [*image, *candidate_values]):
        raise ValueError("all numeric values must be finite")

    best = image[:]
    best_correct = True

    for offsets in product(candidate_values, repeat=len(image)):
        candidate = []
        for pixel, offset in zip(image, offsets):
            projected = pixel + epsilon * offset
            projected = max(pixel - epsilon, min(pixel + epsilon, projected))
            candidate.append(max(0.0, min(1.0, projected)))

        if not predict(tuple(candidate)):
            return list(candidate), False

    return best, best_correct
