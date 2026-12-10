import numpy as np
import pytest

from test_support import load_module

toxic = load_module("toxic_baseline", "kaggle/toxic-comment-classification/baseline.py")


def test_tfidf_baseline_fits_multilabel_text_and_predicts_probabilities() -> None:
    texts = ["kind words", "nice person", "bad insult", "awful abuse"] * 2
    labels = np.array([[0, 0], [0, 0], [1, 1], [1, 0]] * 2)
    model = toxic.train_tfidf_baseline(texts, labels, max_features=100)
    probabilities = model.predict_proba(["kind person", "awful insult"])
    assert probabilities.shape == (2, 2)
    assert np.isfinite(probabilities).all()


def test_column_auc_averages_defined_labels_and_checks_shapes() -> None:
    auc = toxic.average_column_auc(
        [[0.9, 0.1], [0.8, 0.2], [0.2, 0.8], [0.1, 0.9]],
        [[1, 0], [1, 0], [0, 1], [0, 1]],
    )
    assert auc == pytest.approx(1.0)
    with pytest.raises(ValueError):
        toxic.average_column_auc([[0.5]], [[0, 1]])
