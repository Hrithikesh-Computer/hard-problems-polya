import math
import random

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


def test_maximum_distance_matches_dense_reference_on_random_segments() -> None:
    rng = random.Random(1515)

    def dense_reference(
        points: tuple[tuple[float, float], tuple[float, float], tuple[float, float], tuple[float, float]],
    ) -> float:
        start_a, end_a, start_b, end_b = points
        va = (end_a[0] - start_a[0], end_a[1] - start_a[1])
        vb = (end_b[0] - start_b[0], end_b[1] - start_b[1])
        return max(
            math.hypot(
                (start_a[0] + va[0] * t) - (start_b[0] + vb[0] * t),
                (start_a[1] + va[1] * t) - (start_b[1] + vb[1] * t),
            )
            for t in (step / 10000 for step in range(10001))
        )

    for _ in range(300):
        segments = tuple((rng.uniform(-20.0, 20.0), rng.uniform(-20.0, 20.0)) for _ in range(4))
        actual = solution.maximum_distance(*segments)
        reference = dense_reference(segments)
        assert actual + 1e-3 >= reference
