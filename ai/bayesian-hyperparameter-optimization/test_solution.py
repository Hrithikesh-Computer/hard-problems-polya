import math

import pytest

from test_support import load_module

module = load_module("bayesian_optimization", "ai/bayesian-hyperparameter-optimization/solution.py")


def test_acquisition_functions_and_seeded_random_search() -> None:
    assert module.upper_confidence_bound(0.5, 0.1) == pytest.approx(0.7)
    assert module.expected_improvement(best=0.5, mean=0.7, uncertainty=0.0) == 0.0
    first = module.random_search(lambda point: -((point[0] - 0.25) ** 2), [(0.0, 1.0)], 20, seed=3)
    second = module.random_search(lambda point: -((point[0] - 0.25) ** 2), [(0.0, 1.0)], 20, seed=3)
    assert first == second
    assert 0.0 <= first[0][0] <= 1.0
    assert math.isfinite(first[1])


@pytest.mark.parametrize(
    ("bounds", "evaluations"),
    [
        ([], 1),
        ([(1.0, 0.0)], 1),
        ([(0.0, float("inf"))], 1),
        ([(0.0, 1.0)], 0),
    ],
)
def test_random_search_rejects_invalid_space_or_budget(bounds, evaluations) -> None:
    with pytest.raises((TypeError, ValueError)):
        module.random_search(lambda point: 0.0, bounds, evaluations)


def test_acquisition_functions_reject_invalid_uncertainty() -> None:
    with pytest.raises(ValueError):
        module.upper_confidence_bound(0.5, -0.1)
    with pytest.raises(ValueError):
        module.expected_improvement(0.5, 0.7, -0.1)
