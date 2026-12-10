from itertools import combinations

Point = tuple[int, int]


def _cross(a: Point, b: Point, c: Point) -> int:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _convex_hull(points: list[Point]) -> list[Point]:
    points = sorted(set(points))
    if len(points) <= 1:
        return points

    def half(sequence: list[Point]) -> list[Point]:
        result: list[Point] = []
        for point in sequence:
            while len(result) >= 2 and _cross(result[-2], result[-1], point) <= 0:
                result.pop()
            result.append(point)
        return result

    lower = half(points)
    upper = half(list(reversed(points)))
    return lower[:-1] + upper[:-1]


def largest_empty_convex_hole_twice(points: list[Point]) -> int:
    """Exact exponential oracle for at most 16 distinct points."""
    points = sorted(set(points))
    if len(points) > 16:
        raise ValueError("the brute-force oracle is limited to 16 distinct points")

    best = 0
    for size in range(3, len(points) + 1):
        for chosen in combinations(points, size):
            polygon = _convex_hull(list(chosen))
            if len(polygon) != size:
                continue
            vertices = set(polygon)
            empty = True
            for point in points:
                if point in vertices:
                    continue
                if all(_cross(polygon[i], polygon[(i + 1) % size], point) > 0 for i in range(size)):
                    empty = False
                    break
            if not empty:
                continue
            area = abs(
                sum(
                    polygon[i][0] * polygon[(i + 1) % size][1] - polygon[(i + 1) % size][0] * polygon[i][1]
                    for i in range(size)
                )
            )
            best = max(best, area)
    return best
