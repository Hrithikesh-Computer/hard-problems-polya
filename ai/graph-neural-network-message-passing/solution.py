"""Dependency-free mean message passing for small feature-labeled graphs."""


def _validate_graph(features: list[list[float]], adjacency: list[list[int]]) -> int:
    if len(features) != len(adjacency):
        raise ValueError("features and adjacency must have the same number of nodes")
    if features and any(len(node) != len(features[0]) for node in features):
        raise ValueError("all nodes must have the same feature dimension")
    node_count = len(features)
    for neighbors in adjacency:
        if any(not isinstance(neighbor, int) or neighbor < 0 or neighbor >= node_count for neighbor in neighbors):
            raise ValueError("adjacency contains an invalid node index")
    return len(features[0]) if features else 0


def graph_message_passing(
    features: list[list[float]], adjacency: list[list[int]], self_weight: float = 0.5
) -> list[list[float]]:
    """Blend each node with the mean of its listed neighbors.

    Duplicate neighbors count repeatedly, directed edges are not symmetrized,
    and isolated nodes retain their own features.
    """
    dimensions = _validate_graph(features, adjacency)
    if not 0.0 <= self_weight <= 1.0:
        raise ValueError("self_weight must be in [0, 1]")
    result = []
    for node, neighbors in enumerate(adjacency):
        updated = [self_weight * features[node][dimension] for dimension in range(dimensions)]
        if neighbors:
            neighbor_weight = (1.0 - self_weight) / len(neighbors)
            for neighbor in neighbors:
                for dimension in range(dimensions):
                    updated[dimension] += neighbor_weight * features[neighbor][dimension]
        else:
            updated = features[node][:]
        result.append(updated)
    return result


def graph_readout(features: list[list[float]]) -> list[float]:
    """Return a permutation-invariant mean of node embeddings."""
    if not features:
        return []
    if any(len(node) != len(features[0]) for node in features):
        raise ValueError("all nodes must have the same feature dimension")
    dimensions = len(features[0])
    return [sum(node[dimension] for node in features) / len(features) for dimension in range(dimensions)]
