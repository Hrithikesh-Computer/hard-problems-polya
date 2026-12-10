from fractions import Fraction
from functools import cmp_to_key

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


def _bounded(lines: list[Line]) -> bool:
    directions = [(a, b) for a, b, _ in lines if a != 0 or b != 0]
    if len(directions) < 3:
        return False

    def half(vector: tuple[Fraction, Fraction]) -> int:
        x, y = vector
        return 0 if y > 0 or (y == 0 and x >= 0) else 1

    def compare(first: tuple[Fraction, Fraction], second: tuple[Fraction, Fraction]) -> int:
        first_half, second_half = half(first), half(second)
        if first_half != second_half:
            return first_half - second_half
        turn = first[0] * second[1] - first[1] * second[0]
        return -1 if turn > 0 else 1 if turn < 0 else 0

    directions.sort(key=cmp_to_key(compare))
    unique: list[tuple[Fraction, Fraction]] = []
    for direction in directions:
        if not unique or (
            unique[-1][0] * direction[1] != unique[-1][1] * direction[0]
            or unique[-1][0] * direction[0] + unique[-1][1] * direction[1] < 0
        ):
            unique.append(direction)
    if len(unique) < 3:
        return False
    return all(
        first[0] * second[1] - first[1] * second[0] > 0 for first, second in zip(unique, unique[1:] + unique[:1])
    )


def half_plane_intersection(lines: list[Line]) -> list[Point] | None:
    if any(a == 0 and b == 0 and c < 0 for a, b, c in lines) or not _bounded(lines):
        return None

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
    lower: list[Point] = []
    for point in candidates:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], point) <= 0:
            lower.pop()
        lower.append(point)
    upper: list[Point] = []
    for point in reversed(candidates):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], point) <= 0:
            upper.pop()
        upper.append(point)
    return lower[:-1] + upper[:-1]
