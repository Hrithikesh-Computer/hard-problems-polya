import math


def suspicious_label_clusters(
    features: list[list[float]], labels: list[int], epsilon: float = 1e-9
) -> list[tuple[tuple[float, ...], int]]:
    if len(features) != len(labels):
        raise ValueError("features and labels must have equal length")
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")
    if features and any(len(feature) != len(features[0]) for feature in features):
        raise ValueError("all feature rows must have the same dimension")
    if any(not math.isfinite(value) for feature in features for value in feature):
        raise ValueError("features must contain only finite values")
    clusters: dict[tuple[tuple[float, ...], int], int] = {}
    for feature, label in zip(features, labels):
        rounded = tuple(round(value / epsilon) * epsilon for value in feature)
        clusters[(rounded, label)] = clusters.get((rounded, label), 0) + 1
    threshold = max(2, math.ceil(len(features) * 0.01))
    suspicious = [(feature, count) for (feature, _), count in clusters.items() if count >= threshold]
    return sorted(suspicious, key=lambda item: item[1], reverse=True)


def leave_one_cluster_validation(scores_without_cluster: list[float]) -> float:
    if not scores_without_cluster:
        return 0.0
    return sum(scores_without_cluster) / len(scores_without_cluster)


def remove_near_cluster(
    features: list[list[float]], labels: list[int], centre: tuple[float, ...], radius: float
) -> tuple[list[list[float]], list[int]]:
    if len(features) != len(labels):
        raise ValueError("features and labels must have equal length")
    if radius < 0:
        raise ValueError("radius must be non-negative")
    if any(len(feature) != len(centre) for feature in features):
        raise ValueError("centre and feature dimensions must match")
    kept_features = []
    kept_labels = []
    for feature, label in zip(features, labels):
        distance = math.sqrt(sum((value - centre[index]) ** 2 for index, value in enumerate(feature)))
        if distance > radius:
            kept_features.append(feature[:])
            kept_labels.append(label)
    return kept_features, kept_labels
