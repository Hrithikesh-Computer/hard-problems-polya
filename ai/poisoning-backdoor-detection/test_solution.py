from test_support import load_module

module = load_module("poisoning_backdoor_detection", "ai/poisoning-backdoor-detection/solution.py")


def test_duplicate_label_clusters_and_filtering() -> None:
    features = [[0.0, 0.0], [1.0, 1.0], [1.0, 1.0], [1.0, 1.0]]
    labels = [0, 1, 1, 1]
    assert module.suspicious_label_clusters(features, labels) == [((1.0, 1.0), 3)]

    kept, kept_labels = module.remove_near_cluster(features, labels, (1.0, 1.0), radius=0.1)
    assert kept == [[0.0, 0.0]]
    assert kept_labels == [0]


def test_small_unique_dataset_is_not_all_flagged() -> None:
    assert module.suspicious_label_clusters([[0.0], [1.0], [2.0]], [0, 1, 0]) == []
    assert module.leave_one_cluster_validation([0.6, 0.8]) == 0.7


def test_detector_validates_dimensions_and_radius() -> None:
    for operation in (
        lambda: module.suspicious_label_clusters([[1.0], [1.0, 2.0]], [0, 0]),
        lambda: module.remove_near_cluster([[1.0]], [0, 1], (1.0,), 0.1),
        lambda: module.remove_near_cluster([[1.0]], [0], (1.0,), -1.0),
    ):
        try:
            operation()
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input was accepted")


def test_detector_rejects_non_finite_scale_and_geometry() -> None:
    for operation in (
        lambda: module.suspicious_label_clusters([[1.0], [1.0]], [0, 0], epsilon=float("inf")),
        lambda: module.remove_near_cluster([[1.0]], [0], (float("nan"),), 0.1),
        lambda: module.remove_near_cluster([[float("inf")]], [0], (1.0,), 0.1),
        lambda: module.remove_near_cluster([[1.0]], [0], (1.0,), float("nan")),
    ):
        try:
            operation()
        except ValueError:
            pass
        else:
            raise AssertionError("non-finite input was accepted")
