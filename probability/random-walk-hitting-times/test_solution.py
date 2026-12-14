import math

import pytest

from test_support import load_module

solution = load_module("random_walk_solution", r"probability\random-walk-hitting-times\solution.py")


def test_symmetric_and_deterministic_walks() -> None:
    assert solution.hitting_probability(0, 4, 2, 0.5) == 0.5
    assert solution.hitting_time(0, 4, 2, 0.5) == 4.0
    assert solution.hitting_probability(0, 4, 2, 0.0) == 1.0
    assert solution.hitting_time(0, 4, 2, 0.0) == 2.0
    assert solution.hitting_probability(0, 4, 2, 1.0) == 0.0
    assert solution.hitting_time(0, 4, 2, 1.0) == 2.0
    assert solution.hitting_probability(0, 4, 2, 0.5000000000001) == 0.5


def test_biased_walk_returns_left_absorption_probability_and_time() -> None:
    assert solution.hitting_probability(0, 4, 2, 0.25) == pytest.approx(0.9)
    assert solution.hitting_time(0, 4, 2, 0.25) == pytest.approx(3.2)
    assert solution.hitting_probability(0, 10, 5, 1e-300) == pytest.approx(1.0)
    assert solution.hitting_time(0, 10, 5, 1e-300) == pytest.approx(5.0)


def test_absorbing_start_and_invalid_walks() -> None:
    assert solution.hitting_probability(0, 4, 0, 0.3) == 0.0
    assert solution.hitting_time(0, 4, 4, 0.3) == 0.0
    with pytest.raises(ValueError):
        solution.hitting_probability(1, 1, 1, 0.5)
    with pytest.raises(ValueError):
        solution.hitting_time(0, 4, 5, 0.5)
    with pytest.raises(ValueError):
        solution.hitting_probability(0, 4, 2, 1.1)
    with pytest.raises(ValueError):
        solution.hitting_time(0, 4, 2, float("nan"))


def test_nearly_symmetric_walk_scales_with_boundary_distance() -> None:
    right = 10**14
    start = right // 2
    probability_right = 0.5000000000001
    log_ratio = math.log1p(-probability_right) - math.log(probability_right)

    expected_left_probability = math.exp(start * log_ratio) / (1 + math.exp(start * log_ratio))
    assert solution.hitting_probability(0, right, start, probability_right) == pytest.approx(
        expected_left_probability, rel=1e-7
    )
    assert solution.hitting_time(0, right, start, probability_right) == pytest.approx(2.4992e26, rel=1e-4)
