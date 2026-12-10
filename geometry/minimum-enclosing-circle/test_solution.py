import random
from math import hypot

import pytest

from test_support import load_module

solution = load_module("minimum_circle_solution", r"geometry\minimum-enclosing-circle\solution.py")
brute = load_module("minimum_circle_brute", r"geometry\minimum-enclosing-circle\brute.py")


def test_collinear_and_duplicate_points() -> None:
    centre, radius = solution.minimum_enclosing_circle([(0, 0), (1, 0), (2, 0), (1, 0)])

    assert centre == (1, 0)
    assert radius == 1
    assert solution.minimum_enclosing_circle([(3, 4), (3, 4)]) == ((3, 4), 0.0)
    with pytest.raises(ValueError):
        solution.minimum_enclosing_circle([])


def test_small_acute_triangle_is_not_treated_as_collinear() -> None:
    points = [(0.0, 0.0), (2e-7, 0.0), (1e-7, 1.5e-7)]
    centre, radius = solution.minimum_enclosing_circle(points)

    assert radius > 1e-7
    assert all(hypot(x - centre[0], y - centre[1]) <= radius + 1e-15 for x, y in points)


def test_random_small_sets_match_brute_force() -> None:
    rng = random.Random(12)
    for _ in range(50):
        points = [(float(rng.randrange(-4, 5)), float(rng.randrange(-4, 5))) for _ in range(rng.randrange(1, 8))]
        centre, radius = solution.minimum_enclosing_circle(points)
        expected_centre, expected_radius = brute.brute(points)

        assert abs(radius - expected_radius) < 1e-7
        assert all(hypot(x - centre[0], y - centre[1]) <= radius + 1e-7 for x, y in points)
        assert hypot(centre[0] - expected_centre[0], centre[1] - expected_centre[1]) < 1e-6
