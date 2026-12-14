import pytest

from test_support import load_module

module = load_module("calibration_fairness", "ai/model-calibration-fairness/solution.py")


def test_calibration_and_group_metrics() -> None:
    labels = [1, 0, 1, 0]
    probabilities = [0.9, 0.2, 0.7, 0.1]
    predictions = [1, 0, 0, 0]
    groups = [0, 0, 1, 1]

    assert 0.0 <= module.calibration_error(labels, probabilities, bins=2) <= 1.0
    assert module.true_positive_rate(labels, predictions) == pytest.approx(0.5)
    assert module.demographic_parity(labels, predictions, groups) == {0: 0.5, 1: 0.0}
    assert module.equalized_opportunity(labels, predictions, groups) == {0: 1.0, 1: 0.0}


def test_fairness_metrics_reject_malformed_inputs() -> None:
    with pytest.raises(ValueError):
        module.calibration_error([], [])
    with pytest.raises(ValueError):
        module.calibration_error([0, 1], [0.2, 0.8], bins=0)
    with pytest.raises(ValueError):
        module.true_positive_rate([0, 1], [1])
    with pytest.raises(ValueError):
        module.demographic_parity([0], [1, 0], [0])


@pytest.mark.parametrize(
    "metric",
    [
        lambda: module.true_positive_rate([2], [1]),
        lambda: module.true_positive_rate([1], [2]),
        lambda: module.demographic_parity([0], [2], [0]),
        lambda: module.equalized_opportunity([2], [1], [0]),
    ],
)
def test_fairness_metrics_reject_non_binary_values(metric) -> None:
    with pytest.raises(ValueError):
        metric()
