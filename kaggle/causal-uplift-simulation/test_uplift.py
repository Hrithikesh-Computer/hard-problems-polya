import numpy as np
import pytest

from test_support import load_module

uplift = load_module("causal_uplift", "kaggle/causal-uplift-simulation/uplift.py")


class MeanLearner:
    def fit(self, features, outcome):
        self.mean = float(np.mean(outcome))
        return self

    def predict(self, features):
        return np.full(len(features), self.mean)


def test_t_learner_returns_treated_minus_control_prediction() -> None:
    features = np.arange(8).reshape(-1, 1)
    treatment = [0, 0, 0, 0, 1, 1, 1, 1]
    outcome = [0, 0, 1, 1, 1, 1, 1, 1]
    effects = uplift.t_learners(features, treatment, outcome, MeanLearner)
    assert effects.tolist() == [0.5] * 8


def test_uplift_curve_is_cumulative_and_checks_lengths() -> None:
    curve = uplift.uplift_curve([1, 0, 1, 0], [1, 0, 1, 0], [0.9, 0.8, 0.2, 0.1], groups=2)
    assert [count for count, _ in curve] == [2, 4]
    with pytest.raises(ValueError):
        uplift.uplift_curve([1], [1, 0], [0.2])
