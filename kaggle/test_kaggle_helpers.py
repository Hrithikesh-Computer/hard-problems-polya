from test_support import load_module


def test_rolling_origin_splits() -> None:
    rolling = load_module("rolling", "kaggle/rolling-origin-validation.py")
    splits = rolling.rolling_origin_splits(12, 6, 2)
    assert len(splits) == 3
    assert all(len(test) == 2 for _, test in splits[:-1])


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
