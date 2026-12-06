from itertools import combinations
from math import hypot

Point = tuple[float, float]


def brute(points: list[Point]) -> tuple[Point, float]:
    if not points:
        raise ValueError("at least one point is required")
    candidates: list[tuple[Point, float]] = []
    for point in points:
        candidates.append((point, 0.0))
    for a, b in combinations(points, 2):
        centre = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        candidates.append((centre, hypot(a[0] - centre[0], a[1] - centre[1])))
    for a, b, c in combinations(points, 3):
        d = 2 * (a[0] * (b[1] - c[1]) + b[0] * (c[1] - a[1]) + c[0] * (a[1] - b[1]))
        if abs(d) < 1e-12:
            continue
        ux = (
            (a[0] * a[0] + a[1] * a[1]) * (b[1] - c[1])
            + (b[0] * b[0] + b[1] * b[1]) * (c[1] - a[1])
            + (c[0] * c[0] + c[1] * c[1]) * (a[1] - b[1])
        ) / d
        uy = (
            (a[0] * a[0] + a[1] * a[1]) * (c[0] - b[0])
            + (b[0] * b[0] + b[1] * b[1]) * (a[0] - c[0])
            + (c[0] * c[0] + c[1] * c[1]) * (b[0] - a[0])
        ) / d
        centre = (ux, uy)
        candidates.append((centre, hypot(a[0] - ux, a[1] - uy)))

    valid = [
        (centre, radius)
        for centre, radius in candidates
        if all(hypot(p[0] - centre[0], p[1] - centre[1]) <= radius + 1e-7 for p in points)
    ]
    return min(valid, key=lambda item: item[1])
