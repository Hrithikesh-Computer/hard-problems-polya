# Neural Architecture Search

- Platform / link: Own AI systems project
- Difficulty: Advanced AI and optimization

## Understand

- Unknown: Select an architecture under an accuracy/computation tradeoff.
- Given: Searchable layer operations, model-size constraints, validation budget.
- Conditions: Penalize latency/parameters and avoid comparing architectures with different training budgets.
- Edge cases: disconnected graphs, invalid dimensions, duplicated operations, search reward hacking.

## Plan

- Simplest case: Search among ReLU/skip/linear blocks for a tiny MLP.
- Brute force: enumerate all small architectures.
- Key insight: early stopping and Pareto-optimal comparisons reduce cost while avoiding a pure parameter-count proxy.
