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
