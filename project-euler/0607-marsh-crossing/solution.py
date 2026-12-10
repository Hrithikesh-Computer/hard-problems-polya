import math


def crossing_time(speeds: list[float], widths: list[float], tangent_distance: float | None = None) -> float:
    """Return the fastest travel time across parallel strips.

    ``widths`` are distances normal to the strip boundaries. ``tangent_distance``
    is the required net displacement parallel to those boundaries. If omitted,
    it describes a straight 45-degree path in these rotated coordinates.
    """
    if not speeds:
        raise ValueError("at least one strip is required")
    if len(speeds) != len(widths):
        raise ValueError("speeds and widths must have the same length")
    if any(not math.isfinite(speed) or speed <= 0 for speed in speeds):
        raise ValueError("speeds must be finite and positive")
    if any(not math.isfinite(width) or width <= 0 for width in widths):
        raise ValueError("widths must be finite and positive")
    if tangent_distance is None:
        tangent_distance = sum(widths)
    if not math.isfinite(tangent_distance):
        raise ValueError("tangent_distance must be finite")
    tangent_distance = abs(tangent_distance)

    if tangent_distance == 0:
        return sum(width / speed for speed, width in zip(speeds, widths))

    def tangent_sum(refraction: float) -> float:
        return sum(
            width * (refraction * speed) / math.sqrt(1.0 - (refraction * speed) ** 2)
            for speed, width in zip(speeds, widths)
        )

    left = 0.0
    right = (1.0 / max(speeds)) * (1.0 - 1e-15)
    for _ in range(200):
        middle = (left + right) / 2
        if tangent_sum(middle) < tangent_distance:
            left = middle
        else:
            right = middle

    refraction = (left + right) / 2
    tangent_components = [
        width * (refraction * speed) / math.sqrt(1.0 - (refraction * speed) ** 2)
        for speed, width in zip(speeds, widths)
    ]
    return sum(math.hypot(width, tangent) / speed for speed, width, tangent in zip(speeds, widths, tangent_components))


def project_euler_answer() -> float:
    """Solve Project Euler 607 for its seven parallel terrain bands."""
    speeds = [10.0, 9.0, 8.0, 7.0, 6.0, 5.0, 10.0]
    marsh_width = 10.0
    plain_width = (100.0 / math.sqrt(2.0) - 5.0 * marsh_width) / 2.0
    widths = [plain_width, *([marsh_width] * 5), plain_width]
    return crossing_time(speeds, widths, tangent_distance=100.0 / math.sqrt(2.0))
