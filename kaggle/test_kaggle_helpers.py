import pytest

from test_support import load_module


def test_grouped_stratified_splits_partition_groups_and_balance_classes() -> None:
    grouped = load_module("grouped_balanced", "kaggle/grouped-stratified-validation.py")
    groups = [group for group in range(6) for _ in range(2)]
    labels = [1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0]

    splits = grouped.grouped_stratified_splits(groups, labels, folds=3, seed=13)

    assert splits == grouped.grouped_stratified_splits(groups, labels, folds=3, seed=13)
    validation_indices = []
    for training, validation in splits:
        assert set(training).isdisjoint(validation)
        assert set(training) | set(validation) == set(range(len(groups)))
        assert {groups[index] for index in training}.isdisjoint({groups[index] for index in validation})
        validation_indices.extend(validation)
        assert sum(labels[index] for index in validation) == 2
        assert len(validation) == 4
    assert sorted(validation_indices) == list(range(len(groups)))


def test_rolling_origin_splits() -> None:
    rolling = load_module("rolling", "kaggle/rolling-origin-validation.py")
    splits = rolling.rolling_origin_splits(12, 6, 2)
    assert len(splits) == 3
    assert all(len(test) == 2 for _, test in splits[:-1])


def test_grouped_stratified_splits_validate_inputs() -> None:
    grouped = load_module("grouped", "kaggle/grouped-stratified-validation.py")
    with pytest.raises(ValueError):
        grouped.grouped_stratified_splits([1, 1], [0, 1], folds=3)
    with pytest.raises(ValueError):
        grouped.grouped_stratified_splits([1, 2], [0, 2], folds=2)


def test_kaggle_baseline_helpers() -> None:
    toxic = load_module("toxic", "kaggle/toxic-comment-classification/baseline.py")
    auc = toxic.average_column_auc(
        [[0.9, 0.1], [0.8, 0.2], [0.2, 0.8], [0.1, 0.9]],
        [[1, 0], [1, 0], [0, 1], [0, 1]],
    )
    assert 0.0 <= auc <= 1.0

    math_task = load_module("math_task", "kaggle/kaggle-ai-math-olympiad/baseline.py")
    assert math_task.majority_answer(["A", "B", "A"]) == "A"
    assert math_task.verified_answer(["bad", "good"], lambda answer: answer == "good") == "good"

    deepfake = load_module("deepfake", "kaggle/deepfake-detection-challenge/baseline.py")
    assert deepfake.temporal_probability([0.1, 0.9]) == 0.5
    assert deepfake.temporal_probability([0.1, 0.9], "max") == 0.9
