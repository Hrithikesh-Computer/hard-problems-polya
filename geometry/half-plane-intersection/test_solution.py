from fractions import Fraction

from test_support import load_module

solution = load_module("half_plane_solution", r"geometry\half-plane-intersection\solution.py")
F = Fraction


def test_intersects_bounded_rectangle_exactly() -> None:
    lines = [(F(-1), F(0), F(0)), (F(1), F(0), F(2)), (F(0), F(-1), F(0)), (F(0), F(1), F(1))]

    assert solution.half_plane_intersection(lines) == [
        (F(0), F(0)),
        (F(2), F(0)),
        (F(2), F(1)),
        (F(0), F(1)),
    ]


def test_triangle_with_redundant_parallel_constraint() -> None:
    lines = [
        (F(-1), F(0), F(0)),
        (F(0), F(-1), F(0)),
        (F(1), F(1), F(1)),
        (F(1), F(0), F(2)),
    ]

    assert solution.half_plane_intersection(lines) == [(F(0), F(0)), (F(1), F(0)), (F(0), F(1))]


def test_returns_none_for_unbounded_or_empty_regions() -> None:
    unbounded = [(F(-1), F(0), F(0)), (F(0), F(-1), F(0)), (F(-1), F(-1), F(-1)), (F(0), F(1), F(2))]
    empty = [(F(1), F(0), F(0)), (F(-1), F(0), F(-1)), (F(0), F(1), F(1)), (F(0), F(-1), F(1))]

    assert solution.half_plane_intersection(unbounded) is None
    assert solution.half_plane_intersection(empty) is None
    assert solution.half_plane_intersection([(F(0), F(0), F(-1))]) is None
