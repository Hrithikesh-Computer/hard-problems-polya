import math


def dense_objective(speeds: list[float], widths: list[float], tangent_distance: float, grid: int = 5001) -> float:
    """Independent dense-grid reference for a tiny strip set."""
    if len(speeds) != len(widths) or not speeds:
        raise ValueError("speeds and widths must be non-empty and equal length")
    if any(speed <= 0 or not math.isfinite(speed) for speed in speeds):
        raise ValueError("speeds must be finite and positive")
    if any(width < 0 or not math.isfinite(width) for width in widths):
        raise ValueError("widths must be finite and non-negative")
    if grid < 2:
        raise ValueError("grid must be at least two")

    def objective(parts: list[float]) -> float:
        if abs(sum(parts) - tangent_distance) > 1e-9:
            return float("inf")
        return sum(math.hypot(width, tangent) / speed for width, tangent, speed in zip(widths, parts, speeds))

    if len(widths) == 1:
        return objective([tangent_distance])

    best = float("inf")
    for step in range(grid + 1):
        first = tangent_distance * step / grid
        remaining = tangent_distance - first
        best = min(best, objective([first, remaining]))
    return best
