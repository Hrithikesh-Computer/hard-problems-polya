def get_min_dist(positions: list[list[int]]) -> float:
    """Return the minimum sum of Euclidean distances to all positions."""
    if not positions:
        return 0.0

    x = sum(px for px, _ in positions) / len(positions)
    y = sum(py for _, py in positions) / len(positions)

    for _ in range(10000):
        wx = wy = denom = 0.0
        exact: tuple[float, float] | None = None
        for px, py in positions:
            distance = ((x - px) ** 2 + (y - py) ** 2) ** 0.5
            if distance < 1e-12:
                exact = (float(px), float(py))
                break
            weight = 1.0 / distance
            wx += px * weight
            wy += py * weight
            denom += weight

        if exact is not None:
            x, y = exact
            break
        nx, ny = wx / denom, wy / denom
        if abs(nx - x) + abs(ny - y) < 1e-12:
            x, y = nx, ny
            break
        x, y = nx, ny

    return sum(((x - px) ** 2 + (y - py) ** 2) ** 0.5 for px, py in positions)
