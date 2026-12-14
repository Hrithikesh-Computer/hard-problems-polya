# Training-Data Poisoning and Backdoor Triage

## Introduction

This project provides small, model-independent checks for repeated
feature/label clusters in training data.

## Use-Case Story

A data curator reviews repeated examples and near-duplicate clusters before
deciding whether further dataset or model investigation is warranted.

## Problem Statement

- **Inputs / data:** Feature vectors and corresponding training labels.
- **Required result / objective:** Flag repeated label-associated feature clusters and optionally filter a selected radius.
- **Constraints / evaluation criteria:** Treat alerts as heuristics, not proof; protect legitimate rare classes and duplicates.

This project provides small, model-independent data checks. It does not train a
classifier, discover arbitrary triggers, or establish that a dataset is
poisoned.

## Visualized

Consider feature vectors `[[0, 0], [0.1, 0], [0, 0.1], [5, 5]]` with labels
`[0, 1, 1, 0]`. The two nearby points around the origin share label `1`, making
that small cluster a candidate for review under a repeated label-associated
cluster heuristic. It is only an alert: legitimate examples can cluster too,
and these values alone do not prove poisoning or identify a trigger.

## Helpers

`suspicious_label_clusters(features, labels, epsilon=1e-9)` groups rows by
epsilon-rounded feature values and label. It returns `(feature_cluster, count)`
pairs occurring at least twice and at least one percent of the dataset. Rows
must have equal dimensions and finite values. This is a duplicate-cluster
triage heuristic, not a statistical test.

`leave_one_cluster_validation(scores)` averages caller-supplied scores;
`remove_near_cluster(features, labels, centre, radius)` filters examples inside
or on a Euclidean-radius boundary and returns aligned feature/label lists.

```python
from solution import remove_near_cluster, suspicious_label_clusters

clusters = suspicious_label_clusters([[0.0], [1.0], [1.0]], [0, 1, 1])
clean_features, clean_labels = remove_near_cluster(
    [[0.0], [1.0], [1.0]],
    [0, 1, 1],
    centre=(1.0,),
    radius=0.01,
)
```

Run focused tests from the repository root with
`pytest ai/poisoning-backdoor-detection/test_solution.py`.

## Limitations and responsible interpretation

Repeated legitimate records, rare classes, benign duplicates, and rounded
continuous features can trigger alerts; a trigger that does not form a repeated
feature cluster will be missed. Never treat a flag as proof or remove data
automatically. Confirm any suspicion with provenance, clean validation data,
class-aware review, and controlled model evaluation. No real-world attack or
benchmark results are included.
