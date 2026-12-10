import math


def geometric_median_brute(positions: list[list[float]], grid_step: float = 0.125) -> tuple[float, float, float]:
    """Independent dense-grid oracle for small point sets."""
    if not positions:
        raise ValueError("positions must not be empty")
    if not math.isfinite(grid_step) or grid_step <= 0:
        raise ValueError("grid_step must be finite and positive")

    xs = [float(point[0]) for point in positions]
    ys = [float(point[1]) for point in positions]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    if min_x == max_x and min_y == max_y:
        return min_x, min_y, 0.0

    best_x = min_x
    best_y = min_y
    best_distance = float("inf")
    x = min_x
    while x <= max_x + grid_step:
        y = min_y
        while y <= max_y + grid_step:
            distance = sum(math.hypot(x - px, y - py) for px, py in positions)
            if distance < best_distance:
                best_distance = distance
                best_x, best_y = x, y
            y += grid_step
        x += grid_step
    return best_x, best_y, best_distance
