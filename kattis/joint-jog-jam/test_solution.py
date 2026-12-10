import math

import pytest

from test_support import load_module

solution = load_module(
    "joint_jog_jam_solution",
    "kattis/joint-jog-jam/solution.py",
)


def test_maximum_separation_occurs_at_endpoint_for_linear_motion() -> None:
    assert solution.maximum_distance(
        (0.0, 0.0),
        (10.0, 0.0),
        (0.0, 2.0),
        (0.0, 2.0),
    ) == pytest.approx(math.sqrt(104.0))


def test_identical_motion_has_zero_separation() -> None:
    start = (1.0, 2.0)
    end = (5.0, -3.0)
    assert solution.maximum_distance(start, end, start, end) == 0.0


def test_relative_endpoint_distance_and_stationary_pair() -> None:
    result = solution.maximum_distance((0.0, 0.0), (1.0, 1.0), (3.0, 4.0), (3.0, 4.0))
    assert result == pytest.approx(math.sqrt(25.0))
