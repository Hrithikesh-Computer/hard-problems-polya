from math import hypot
from random import Random

Point = tuple[float, float]


def inside(point: Point, centre: Point, radius: float, eps: float = 1e-9) -> bool:
    return hypot(point[0] - centre[0], point[1] - centre[1]) <= radius + eps


def circle_two(a: Point, b: Point) -> tuple[Point, float]:
    centre = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    return centre, hypot(a[0] - centre[0], a[1] - centre[1])


def circle_three(a: Point, b: Point, c: Point) -> tuple[Point, float] | None:
    d = 2 * (a[0] * (b[1] - c[1]) + b[0] * (c[1] - a[1]) + c[0] * (a[1] - b[1]))
    if abs(d) < 1e-12:
        return None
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
    return centre, hypot(a[0] - ux, a[1] - uy)


def minimum_enclosing_circle(points: list[Point]) -> tuple[Point, float]:
    if not points:
        raise ValueError("at least one point is required")

    shuffled = points[:]
    Random(0).shuffle(shuffled)
    centre, radius = shuffled[0], 0.0
    for i, point in enumerate(shuffled):
        if inside(point, centre, radius):
            continue
        centre, radius = circle_two(shuffled[0], point)
        for j in range(i):
            other = shuffled[j]
            if inside(other, centre, radius):
                continue
            centre, radius = circle_two(other, point)
            for k in range(j):
                third = shuffled[k]
                if inside(third, centre, radius):
                    continue
                candidate = circle_three(other, third, point)
                if candidate is not None:
                    centre, radius = candidate
    return centre, radius
