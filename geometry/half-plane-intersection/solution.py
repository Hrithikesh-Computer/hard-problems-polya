from fractions import Fraction

Line = tuple[Fraction, Fraction, Fraction]
Point = tuple[Fraction, Fraction]


def line_intersection(a: Line, b: Line) -> Point:
    a1, b1, c1 = a
    a2, b2, c2 = b
    det = a1 * b2 - a2 * b1
    if det == 0:
        raise ValueError("parallel")
    return ((c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det)


def cross(a: Point, b: Point, c: Point) -> Fraction:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def half_plane_intersection(lines: list[Line]) -> list[Point] | None:
    candidates: list[Point] = []
    for i, line_a in enumerate(lines):
        for line_b in lines[i + 1 :]:
            try:
                point = line_intersection(line_a, line_b)
            except ValueError:
                continue
            if all(a * point[0] + b * point[1] <= c for a, b, c in lines):
                if point not in candidates:
                    candidates.append(point)
    if len(candidates) < 3:
        return None
    candidates.sort()
    hull: list[Point] = []
    for point in candidates:
        while len(hull) >= 2 and cross(hull[-2], hull[-1], point) <= 0:
            hull.pop()
        hull.append(point)
    for point in reversed(candidates):
        while len(hull) >= 2 and cross(hull[-2], hull[-1], point) <= 0:
            hull.pop()
        hull.append(point)
    hull.pop()
    return hull
