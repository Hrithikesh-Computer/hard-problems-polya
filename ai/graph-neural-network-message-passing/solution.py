def graph_message_passing(
    features: list[list[float]], adjacency: list[list[int]], self_weight: float = 0.5
) -> list[list[float]]:
    result = []
    for node, neighbors in enumerate(adjacency):
        dimensions = len(features[node])
        updated = [self_weight * features[node][dimension] for dimension in range(dimensions)]
        if neighbors:
            neighbor_weight = (1.0 - self_weight) / len(neighbors)
            for neighbor in neighbors:
                for dimension in range(dimensions):
                    updated[dimension] += neighbor_weight * features[neighbor][dimension]
        result.append(updated)
    return result


def graph_readout(features: list[list[float]]) -> list[float]:
    if not features:
        return []
    dimensions = len(features[0])
    return [sum(node[dimension] for node in features) / len(features) for dimension in range(dimensions)]
