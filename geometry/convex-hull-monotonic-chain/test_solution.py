from test_support import load_module

solution = load_module("convex_hull_solution", r"geometry\convex-hull-monotonic-chain\solution.py")


def test_hull_deduplicates_points_and_handles_collinear_inputs() -> None:
    points = [(2, 0), (0, 0), (1, 0), (0, 0)]

    assert solution.convex_hull(points) == [(0, 0), (2, 0)]
    assert solution.convex_hull(points, include_collinear=True) == [(0, 0), (1, 0), (2, 0)]
    assert solution.convex_hull([(4, 5), (4, 5)]) == [(4, 5)]


def test_hull_returns_counterclockwise_boundary_vertices() -> None:
    points = [(0, 0), (2, 0), (2, 2), (0, 2), (1, 1)]
    hull = solution.convex_hull(points)

    assert hull == [(0, 0), (2, 0), (2, 2), (0, 2)]
    assert all(solution.cross(hull[i - 1], hull[i], hull[(i + 1) % len(hull)]) > 0 for i in range(len(hull)))
