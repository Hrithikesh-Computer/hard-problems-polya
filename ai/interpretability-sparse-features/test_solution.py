from test_support import load_module

module = load_module("sparse_feature_interpretability", "ai/interpretability-sparse-features/solution.py")


def linear_predict(values: list[float]) -> float:
    return 2 * values[0] + values[1]


def test_subset_search_masks_unselected_features() -> None:
    subset, error = module.subset_fidelity(linear_predict, [2.0, 3.0], [0.0, 0.0], 2, tolerance=0.1)
    assert subset == (0, 1)
    assert error == 0.0
    assert module.feature_ablation_curve(linear_predict, [2.0, 3.0], [0.0, 0.0]) == [
        (0, 0.0),
        (1, 4.0),
        (2, 7.0),
    ]


def test_exact_shapley_values_and_sparse_summary() -> None:
    attributions = module.shapley_values(linear_predict, [2.0, 3.0], [0.0, 0.0])
    assert attributions == [4.0, 3.0]
    explanation = module.sparse_explanation(linear_predict, [2.0, 3.0], [0.0, 0.0], 1)
    assert explanation["contributions"] == [{"feature": 0, "contribution": 4.0}]
    assert explanation["omitted_contribution"] == 3.0
    assert explanation["residual"] == 3.0


def test_interpretability_helpers_validate_inputs() -> None:
    for operation in (
        lambda: module.subset_fidelity(lambda values: sum(values), [1.0], [], 1),
        lambda: module.shapley_values(lambda values: sum(values), [1.0], []),
        lambda: module.sparse_explanation(lambda values: sum(values), [1.0], [0.0], -1),
    ):
        try:
            operation()
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input was accepted")
