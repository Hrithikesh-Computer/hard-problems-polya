import random

from test_support import load_module

solution = load_module("kattis_hull_solution", "kattis/convex-hull/solution.py")


def _cross(a: tuple[int, int], b: tuple[int, int], c: tuple[int, int]) -> int:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _assert_valid_hull(points: list[tuple[int, int]]) -> None:
    hull = solution.convex_hull(points)
    assert len(hull) == len(set(hull))
    assert set(hull) <= set(points)
    if len(hull) == 1:
        assert all(point == hull[0] for point in points)
        return
    if len(hull) == 2:
        assert all(_cross(hull[0], hull[1], point) == 0 for point in points)
        return

    assert all(
        _cross(hull[index], hull[(index + 1) % len(hull)], point) >= 0 for index in range(len(hull)) for point in points
    )
    assert all(_cross(hull[index - 1], hull[index], hull[(index + 1) % len(hull)]) > 0 for index in range(len(hull)))


def test_hull_handles_duplicate_collinear_and_interior_points() -> None:
    points = [
        (0, 0),
        (2, 0),
        (2, 2),
        (0, 2),
        (1, 1),
        (1, 0),
        (0, 0),
    ]

    assert set(solution.convex_hull(points)) == {
        (0, 0),
        (2, 0),
        (2, 2),
        (0, 2),
    }
    _assert_valid_hull(points)
    _assert_valid_hull([(0, 0), (1, 1), (2, 2), (1, 1)])


def test_hull_properties_on_seeded_random_inputs() -> None:
    rng = random.Random(901)
    for _ in range(500):
        points = [(rng.randint(-20, 20), rng.randint(-20, 20)) for _ in range(rng.randint(1, 30))]
        _assert_valid_hull(points)
