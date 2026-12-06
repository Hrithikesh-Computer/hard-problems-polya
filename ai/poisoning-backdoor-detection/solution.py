def suspicious_label_clusters(features: list[list[float]], labels: list[int], epsilon: float = 1e-9) -> list[tuple[tuple[float, ...], int]]:
    clusters: dict[tuple[tuple[float, ...], int], int] = {}
    for feature, label in zip(features, labels):
        rounded = tuple(round(value/epsilon)*epsilon for value in feature)
        key = (rounded, label)
        clusters[key] = clusters.get(key, 0)+1
    threshold = max(1, len(features)//100)
    return sorted(((features, count) for (features, _), count in clusters.items() if count >= threshold), key=lambda item: item[1], reverse=True)


def leave_one_cluster_validation(scores_without_cluster: list[float]) -> float:
    if not scores_without_cluster:
        return 0.0
    return sum(scores_without_cluster)/len(scores_without_cluster)
