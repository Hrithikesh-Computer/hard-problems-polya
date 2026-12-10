from test_support import load_module

deepfake = load_module("deepfake_baseline", "kaggle/deepfake-detection-challenge/baseline.py")


def test_frame_sampling_is_deterministic_and_bounded() -> None:
    first = deepfake.deterministic_frame_indices(20, 5, seed=7)
    assert first == deepfake.deterministic_frame_indices(20, 5, seed=7)
    assert len(first) == len(set(first)) == 5
    assert first == sorted(first)
    assert deepfake.deterministic_frame_indices(3, 5) == [0, 1, 2]


def test_grouped_video_splits_do_not_leak_groups() -> None:
    groups = ["a", "a", "b", "b", "c", "c", "d", "d"]
    labels = [0, 0, 1, 1, 0, 0, 1, 1]
    for train_indices, validation_indices in deepfake.grouped_video_splits(groups, labels, folds=2):
        train_groups = {groups[index] for index in train_indices}
        validation_groups = {groups[index] for index in validation_indices}
        assert train_groups.isdisjoint(validation_groups)
