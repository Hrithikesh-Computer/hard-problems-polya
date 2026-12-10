from numerical_tolerances import GEOMETRY_EPS


def squared_distance(a: tuple[float, float], b: tuple[float, float]) -> float:
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def maximum_distance(
    start_a: tuple[float, float], end_a: tuple[float, float], start_b: tuple[float, float], end_b: tuple[float, float]
) -> float:
    va = (end_a[0] - start_a[0], end_a[1] - start_a[1])
    vb = (end_b[0] - start_b[0], end_b[1] - start_b[1])
    delta = (start_a[0] - start_b[0], start_a[1] - start_b[1])
    relative = (va[0] - vb[0], va[1] - vb[1])

    a = relative[0] ** 2 + relative[1] ** 2
    b = 2 * (delta[0] * relative[0] + delta[1] * relative[1])

    if abs(a) < GEOMETRY_EPS:
        candidates: tuple[float, ...] = (0.0, 1.0)
    else:
        vertex = -b / (2 * a)
        candidates = (0.0, 1.0, min(1.0, max(0.0, vertex)))
    return (
        max(
            squared_distance(
                (start_a[0] + va[0] * t, start_a[1] + va[1] * t),
                (start_b[0] + vb[0] * t, start_b[1] + vb[1] * t),
            )
            for t in candidates
        )
        ** 0.5
    )
