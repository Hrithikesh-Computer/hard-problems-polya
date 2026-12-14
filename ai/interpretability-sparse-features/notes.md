# Sparse, Model-Agnostic Feature Explanations

## Introduction

The helpers explain a scalar prediction for a short feature vector, using
explicit perturbations and exact coalition enumeration. No model or dataset is
bundled; pass a deterministic callable `predict(list[float]) -> float`.

## Visualized

For `predict([a, b]) = 2a + b`, sample `[3, 1]`, and baseline `[0, 0]`, the
prediction changes from `0` to `7`. The exact Shapley attributions are `6` for
the first feature and `1` for the second, summing to that difference. If a
one-feature explanation keeps only the first feature, it omits attribution
`1`; this local accounting does not make the feature causal.

## Use-Case Story

A model reviewer wants to explain one model decision to a user with a short,
inspectable feature vector. The reviewer needs a sparse attribution that is
easy to verify and clearly marked as an exact local approximation rather than
a claim about global or causal importance.

## Problem Statement

- **Inputs / data:** A scalar prediction function, one feature sample, a baseline sample, and a maximum number of features.
- **Required result / objective:** Compute subset fidelity, an ablation curve, exact sparse Shapley-like attributions, and an omitted-attribution residual.
- **Constraints / evaluation criteria:** Small feature counts, finite numeric inputs, exact coalition enumeration, and a clear out-of-distribution caveat.

## Explanation methods

`subset_fidelity(predict, sample, mask_values, maximum_features, tolerance=0)`
searches feature subsets to retain while masking every other feature. It
returns the smallest retained subset whose prediction error is within the
tolerance, if one exists; otherwise it returns the subset with lowest error.

`feature_ablation_curve` reports the worst output change among all subsets of
each size when those selected features are replaced by their mask values.
`shapley_values` computes exact Shapley attributions relative to a baseline;
their sum equals the prediction difference from that baseline, up to floating
point error. `sparse_explanation` keeps the largest absolute attributions and
reports the omitted sum and residual. Coalition enumeration is exponential.

```python
from solution import sparse_explanation

predict = lambda features: 2 * features[0] + features[1]
result = sparse_explanation(predict, [3.0, 1.0], [0.0, 0.0], maximum_features=1)
```

Run focused tests from the repository root with
`pytest ai/interpretability-sparse-features/test_solution.py`.

## Scope and limitations

Masking can create out-of-distribution inputs, and correlated features can
share or redistribute attribution. Exact enumeration becomes impractical as
feature count grows; use only small toy inputs. These are local explanations
of one scalar output, not proof of causal importance, global model behavior, or
feature safety.
