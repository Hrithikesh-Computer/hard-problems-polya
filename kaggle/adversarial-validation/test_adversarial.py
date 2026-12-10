import numpy as np
import pytest
from sklearn.linear_model import LogisticRegression

from test_support import load_module

adversarial = load_module("adversarial_validation", "kaggle/adversarial-validation/adversarial.py")


def test_train_test_auc_detects_a_simple_distribution_shift() -> None:
    train = np.zeros((12, 1))
    test = np.ones((12, 1))
    auc = adversarial.train_test_auc(train, test, LogisticRegression)
    assert auc > 0.95


def test_train_test_auc_checks_feature_shapes() -> None:
    with pytest.raises(ValueError):
        adversarial.train_test_auc(np.ones((3, 1)), np.ones((3, 2)), LogisticRegression)


def test_train_test_auc_rejects_nonfinite_features() -> None:
    with pytest.raises(ValueError):
        adversarial.train_test_auc(np.array([[0.0], [np.nan]]), np.ones((2, 1)), LogisticRegression)
