def finite_difference_gradient(function, point: list[float], epsilon: float = 1e-5) -> list[float]:
    gradient = []
    for index in range(len(point)):
        forward = point[:]
        backward = point[:]
        forward[index] += epsilon
        backward[index] -= epsilon
        gradient.append((function(forward) - function(backward)) / (2 * epsilon))
    return gradient


def relative_gradient_error(analytic: list[float], numerical: list[float]) -> float:
    if len(analytic) != len(numerical):
        raise ValueError("gradient lengths must match")
    numerator = sum((a - n) ** 2 for a, n in zip(analytic, numerical)) ** 0.5
    denominator = sum(a * a + n * n for a, n in zip(analytic, numerical)) ** 0.5
    return numerator / max(denominator, 1e-12)
