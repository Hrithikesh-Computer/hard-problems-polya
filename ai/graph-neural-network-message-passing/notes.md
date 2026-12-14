# Graph Neural Network Message Passing

## Introduction

The project shows mean-based neighbor aggregation and a permutation-invariant
readout for small graphs.

## Use-Case Story

A learner updates node features using local graph neighbors, then summarizes
the node embeddings into one graph-level representation.

## Problem Statement

- **Inputs / data:** Node feature vectors and directed adjacency lists.
- **Required result / objective:** Updated node features and a graph-level mean readout.
- **Constraints / evaluation criteria:** Preserve node permutation behavior and handle isolated nodes.

The project shows one mean-aggregation update over a small graph and a
permutation-invariant graph readout. Inputs are Python lists; no graph package
or dataset is needed.

## Visualized

With features `[[1, 0], [0, 1]]`, directed neighbors `[[1], [0]]`, and the
default self weight `0.5`, the two updated vectors are
`0.5*[1, 0] + 0.5*[0, 1] = [0.5, 0.5]` and
`0.5*[0, 1] + 0.5*[1, 0] = [0.5, 0.5]`. Their component-wise mean readout is
`[0.5, 0.5]`. With no listed neighbors, a node keeps its original vector.

## Semantics

`graph_message_passing(features, adjacency, self_weight=0.5)` blends each
feature vector with the mean of its listed neighbors:
`self_weight * self + (1 - self_weight) * neighbor_mean`. Adjacency rows are
directed as provided; the function does not symmetrize them. Repeated neighbors
count repeatedly. An isolated node preserves its full feature vector.

`graph_readout(node_embeddings)` returns the component-wise mean and `[]` for
an empty graph. Node vectors must have a consistent dimension and neighbor
indices must be in range.

```python
from solution import graph_message_passing, graph_readout

features = [[1.0, 0.0], [0.0, 1.0]]
updated = graph_message_passing(features, [[1], [0]])
graph_embedding = graph_readout(updated)
```

Run focused tests from the repository root with
`pytest ai/graph-neural-network-message-passing/test_solution.py`.

## Scope and limitations

This is one fixed linear aggregation step, not a trainable GNN. It has no
learned projection, activation, normalization, pooling hierarchy, labels, or
training procedure. Repeated mean updates can smooth away distinctions, and a
mean readout cannot preserve all graph structure.
