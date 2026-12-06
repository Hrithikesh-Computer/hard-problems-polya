def suspicious_label_clusters(
    features: list[list[float]], labels: list[int], epsilon: float = 1e-9
) -> list[tuple[tuple[float, ...], int]]:
    if len(features) != len(labels):
        raise ValueError("features and labels must have equal length")
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")
    clusters: dict[tuple[tuple[float, ...], int], int] = {}
    for feature, label in zip(features, labels):
        rounded = tuple(round(value / epsilon) * epsilon for value in feature)
        clusters[(rounded, label)] = clusters.get((rounded, label), 0) + 1
    threshold = max(1, len(features) // 100)
    suspicious = [(feature, count) for (feature, _), count in clusters.items() if count >= threshold]
    return sorted(suspicious, key=lambda item: item[1], reverse=True)


def leave_one_cluster_validation(scores_without_cluster: list[float]) -> float:
    if not scores_without_cluster:
        return 0.0
    return sum(scores_without_cluster) / len(scores_without_cluster)


def remove_near_cluster(
    features: list[list[float]], labels: list[int], centre: tuple[float, ...], radius: float
) -> tuple[list[list[float]], list[int]]:
    kept_features = []
    kept_labels = []
    for feature, label in zip(features, labels):
        distance = sum((value - centre[index]) ** 2 for index, value in enumerate(feature)) ** 0.5
        if distance > radius:
            kept_features.append(feature)
            kept_labels.append(label)
    return kept_features, kept_labels
