from itertools import combinations


def generate_points(count: int) -> list[tuple[int, int]]:
    points: list[tuple[int, int]] = []
    seed = 290797
    for _ in range(count):
        seed = seed * seed % 50515093
        x = seed % 200 - 100
        seed = seed * seed % 50515093
        y = seed % 200 - 100
        points.append((x, y))
    return points


def cross(a: tuple[int, int], b: tuple[int, int], c: tuple[int, int]) -> int:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def twice_area(polygon: list[tuple[int, int]]) -> int:
    return abs(
        sum(
            polygon[i][0] * polygon[(i + 1) % len(polygon)][1]
            - polygon[(i + 1) % len(polygon)][0] * polygon[i][1]
            for i in range(len(polygon))
        )
    )


def largest_empty_convex_hole(points: list[tuple[int, int]]) -> int:
    best = 0
    for size in range(3, len(points) + 1):
        for polygon in combinations(points, size):
            signs = [
                cross(polygon[i - 1], polygon[i], polygon[(i + 1) % size])
                for i in range(size)
            ]
            if not (all(value >= 0 for value in signs) or all(value <= 0 for value in signs)):
                continue
            if set(polygon) != set(polygon):
                continue
            polygon_set = set(polygon)
            empty = True
            for point in points:
                if point in polygon_set:
                    continue
                inside_ccw = all(
                    cross(polygon[i], polygon[(i + 1) % size], point) >= 0 for i in range(size)
                )
                inside_cw = all(
                    cross(polygon[i], polygon[(i + 1) % size], point) <= 0 for i in range(size)
                )
                if not (inside_ccw or inside_cw):
                    empty = False
                    break
            if empty:
                best = max(best, twice_area(list(polygon)))
    return best
