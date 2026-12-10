import math
from numbers import Real

from numerical_tolerances import GEOMETRIC_MEDIAN_EPS


def get_min_dist(positions: list[list[int]]) -> float:
    """Return the minimum sum of Euclidean distances to all positions."""
    if not positions:
        raise ValueError("positions must not be empty")
    for point in positions:
        if len(point) != 2:
            raise ValueError("each position must contain exactly two coordinates")
        for coordinate in point:
            if isinstance(coordinate, bool) or not isinstance(coordinate, Real) or not math.isfinite(float(coordinate)):
                raise ValueError("coordinates must be finite real numbers")

    x = sum(px for px, _ in positions) / len(positions)
    y = sum(py for _, py in positions) / len(positions)

    for _ in range(10000):
        wx = wy = denom = 0.0
        exact: tuple[float, float] | None = None
        for px, py in positions:
            distance = math.hypot(x - px, y - py)
            if distance < GEOMETRIC_MEDIAN_EPS:
                exact = (float(px), float(py))
                break
            weight = 1.0 / distance
            wx += px * weight
            wy += py * weight
            denom += weight

        if exact is not None:
            x, y = exact
            break
        nx, ny = wx / denom, wy / denom
        if abs(nx - x) + abs(ny - y) < GEOMETRIC_MEDIAN_EPS:
            x, y = nx, ny
            break
        x, y = nx, ny

    return sum(math.hypot(x - px, y - py) for px, py in positions)
