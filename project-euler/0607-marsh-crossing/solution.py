import math


def crossing_time(speeds: list[float], widths: list[float]) -> float:
    """Return minimum crossing time for parallel strips."""
    if len(speeds) != len(widths):
        raise ValueError("speeds and widths must have the same length")

    def objective(tangent: float) -> float:
        if tangent < 0:
            return float("inf")
        cosine = 1.0 / math.sqrt(1.0 + tangent * tangent)
        horizontal = sum(width * tangent for width in widths)
        vertical_time = sum(width / (speed * cosine) for speed, width in zip(speeds, widths))
        return horizontal + vertical_time

    left, right = 0.0, 10.0
    for _ in range(200):
        m1 = left + (right - left) / 3
        m2 = right - (right - left) / 3
        if objective(m1) <= objective(m2):
            right = m2
        else:
            left = m1
    return objective((left + right) / 2)
