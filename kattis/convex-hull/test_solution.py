import random
import sys
from io import BytesIO
from types import SimpleNamespace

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


def test_hull_handles_empty_single_and_all_duplicate_inputs() -> None:
    assert solution.convex_hull([]) == []
    assert solution.convex_hull([(4, -2)]) == [(4, -2)]
    assert solution.convex_hull([(3, 5)] * 4) == [(3, 5)]


def test_hull_properties_on_seeded_random_inputs() -> None:
    rng = random.Random(901)
    for _ in range(500):
        points = [(rng.randint(-20, 20), rng.randint(-20, 20)) for _ in range(rng.randint(1, 30))]
        _assert_valid_hull(points)


def test_hull_cli_processes_multiple_cases_and_zero_sentinel(monkeypatch, capsys) -> None:
    data = b"3\n0 0\n2 0\n0 2\n1\n5 5\n0\n"
    monkeypatch.setattr(sys, "stdin", SimpleNamespace(buffer=BytesIO(data)))

    solution.main()

    assert capsys.readouterr().out.splitlines() == [
        "3",
        "0 0",
        "2 0",
        "0 2",
        "1",
        "5 5",
    ]
