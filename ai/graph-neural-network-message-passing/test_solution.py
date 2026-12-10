from test_support import load_module

module = load_module("graph_message_passing", "ai/graph-neural-network-message-passing/solution.py")


def test_message_passing_and_graph_readout() -> None:
    features = [[1.0, 0.0], [3.0, 2.0], [9.0, 4.0]]
    adjacency = [[1], [0], []]
    assert module.graph_message_passing(features, adjacency) == [[2.0, 1.0], [2.0, 1.0], [9.0, 4.0]]
    assert module.graph_readout([[1.0, 3.0], [3.0, 5.0]]) == [2.0, 4.0]
    assert module.graph_readout([]) == []


def test_graph_operations_are_permutation_equivariant() -> None:
    features = [[1.0], [2.0], [8.0]]
    adjacency = [[1], [0, 2], [1]]
    permutation = [2, 0, 1]
    permuted_features = [features[index] for index in permutation]
    inverse = {old: new for new, old in enumerate(permutation)}
    permuted_adjacency = [[inverse[neighbor] for neighbor in adjacency[index]] for index in permutation]
    result = module.graph_message_passing(features, adjacency)
    permuted_result = module.graph_message_passing(permuted_features, permuted_adjacency)
    assert permuted_result == [result[index] for index in permutation]


def test_graph_input_validation() -> None:
    for operation in (
        lambda: module.graph_message_passing([[1.0]], [[1]]),
        lambda: module.graph_message_passing([[1.0], [2.0, 3.0]], [[], []]),
        lambda: module.graph_message_passing([[1.0]], [[]], self_weight=1.1),
    ):
        try:
            operation()
        except ValueError:
            pass
        else:
            raise AssertionError("invalid graph input was accepted")
