def cross(a: tuple[int, int], b: tuple[int, int], c: tuple[int, int]) -> int:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def convex_hull(points: list[tuple[int, int]], include_collinear: bool = False) -> list[tuple[int, int]]:
    unique = sorted(set(points))
    if len(unique) <= 1:
        return unique
    if all(cross(unique[0], unique[-1], point) == 0 for point in unique[1:-1]):
        return unique if include_collinear else [unique[0], unique[-1]]

    lower: list[tuple[int, int]] = []
    for point in unique:
        while len(lower) >= 2:
            turn = cross(lower[-2], lower[-1], point)
            if turn > 0 or (include_collinear and turn == 0):
                break
            lower.pop()
        lower.append(point)

    upper: list[tuple[int, int]] = []
    for point in reversed(unique):
        while len(upper) >= 2:
            turn = cross(upper[-2], upper[-1], point)
            if turn > 0 or (include_collinear and turn == 0):
                break
            upper.pop()
        upper.append(point)

    lower.pop()
    upper.pop()
    return lower + upper
