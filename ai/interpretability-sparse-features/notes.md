# Interpretability with Sparse Features

- Platform / link: Own AI interpretability project
- Difficulty: Advanced explainability

## Understand

- Unknown: Explain a model through sparse, human-readable feature contributions or latent directions.
- Given: model predictions, input features, and a held-out background distribution.
- Conditions: preserve fidelity and sparsity; compare with unstructured ablations.
- Edge cases: correlated features, nonlinear interactions, out-of-domain values, negative/positive cancellation.

## Plan

- Simpler case: linear model with one redundant feature pair.
- Brute force: enumerate all feature subsets for tiny inputs.
- Key insight: stable explanations require repeated sampling or model-agnostic perturbation, not a single gradient snapshot.
