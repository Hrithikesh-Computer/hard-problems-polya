from itertools import combinations
from math import hypot
from random import Random

Point = tuple[float, float]


def inside(point: Point, centre: Point, radius: float, eps: float = 1e-9) -> bool:
    return hypot(point[0] - centre[0], point[1] - centre[1]) <= radius + eps


def circle_two(a: Point, b: Point) -> tuple[Point, float]:
    centre = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    return centre, hypot(a[0] - centre[0], a[1] - centre[1])


def circle_three(a: Point, b: Point, c: Point) -> tuple[Point, float] | None:
    ab_x, ab_y = b[0] - a[0], b[1] - a[1]
    ac_x, ac_y = c[0] - a[0], c[1] - a[1]
    determinant = ab_x * ac_y - ab_y * ac_x
    if determinant == 0:
        return None
    ab_squared = ab_x * ab_x + ab_y * ab_y
    ac_squared = ac_x * ac_x + ac_y * ac_y
    offset_x = (ab_squared * ac_y - ac_squared * ab_y) / (2 * determinant)
    offset_y = (ab_x * ac_squared - ac_x * ab_squared) / (2 * determinant)
    centre = (a[0] + offset_x, a[1] + offset_y)
    return centre, hypot(offset_x, offset_y)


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
                else:
                    centre, radius = max(
                        (circle_two(a, b) for a, b in combinations((other, third, point), 2)),
                        key=lambda circle: circle[1],
                    )
    return centre, radius
