def cross(a: tuple[int, int], b: tuple[int, int], c: tuple[int, int]) -> int:
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])


def brute_hull(points: list[tuple[int, int]]) -> list[tuple[int, int]]:
    points = sorted(set(points))
    if len(points) <= 2:
        return points

    hull: list[tuple[int, int]] = []
    n = len(points)
    for i, a in enumerate(points):
        for j, b in enumerate(points):
            if i == j:
                continue
            ab = cross(a, b, points[(i+1) % n])
            signs = {cross(a, b, c) for c in points}
            if not signs or max(signs) == 0 or min(signs) == 0:
                pass
            if all(cross(a, b, c) <= 0 for c in points) or all(cross(a, b, c) >= 0 for c in points):
                if a not in hull:
                    hull.append(a)
                if b not in hull:
                    hull.append(b)

    hull.sort()
    if len(hull) <= 2:
        return hull

    lower: list[tuple[int, int]] = []
    for p in hull:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) < 0:
            lower.pop()
        lower.append(p)
    upper: list[tuple[int, int]] = []
    for p in reversed(hull):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) < 0:
            upper.pop()
        upper.append(p)
    lower.pop()
    upper.pop()
    return lower + upper
