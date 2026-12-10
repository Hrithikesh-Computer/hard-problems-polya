import math
from itertools import product
from numbers import Real


def box_brute_force(
    image: list[float],
    epsilon: float,
    predict,
    candidate_values: tuple[float, ...] = (-1.0, 0.0, 1.0),
):
    """Dense candidate search for very small binary inputs.

    This is a reference checker, so it intentionally enumerates candidates.
    candidate_values are offsets in multiples of epsilon. The default
    represents negative, unchanged, and positive offsets.
    """
    if not callable(predict):
        raise TypeError("predict must be callable")
    if not image:
        raise ValueError("image must not be empty")
    if isinstance(epsilon, bool) or not isinstance(epsilon, Real) or not math.isfinite(epsilon) or epsilon < 0:
        raise ValueError("epsilon must be finite and non-negative")
    if not candidate_values:
        raise ValueError("candidate_values must not be empty")
    numeric_values = [*image, *candidate_values]
    if any(
        isinstance(value, bool) or not isinstance(value, Real) or not math.isfinite(float(value))
        for value in numeric_values
    ):
        raise ValueError("all numeric values must be finite")
    if any(value < 0.0 or value > 1.0 for value in image):
        raise ValueError("image values must be in [0, 1]")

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
