import pytest

from test_support import load_module

module = load_module("neural_architecture_search", "ai/neural-architecture-search/solution.py")


def test_pareto_frontier_and_architecture_budget() -> None:
    models = [
        {"accuracy": 0.9, "cost": 10},
        {"accuracy": 0.8, "cost": 5},
        {"accuracy": 0.7, "cost": 8},
    ]
    assert module.pareto_frontier(models) == models[:2]
    assert module.architecture_budget([2, 3], 3) == [[], [2], [3]]
    assert module.normalized_objective(0.9, 0.1) == pytest.approx(0.6)


def test_architecture_search_rejects_invalid_metrics_and_budgets() -> None:
    with pytest.raises(ValueError):
        module.pareto_frontier([{"accuracy": float("nan"), "cost": 1}])
    with pytest.raises(ValueError):
        module.architecture_budget([2], -1)
    with pytest.raises(ValueError):
        module.architecture_budget([True], 2)
    with pytest.raises(ValueError):
        module.normalized_objective(1.1, 0.5)
    with pytest.raises(ValueError):
        module.normalized_objective(0.5, 1.0, accuracy_weight=1.1)
