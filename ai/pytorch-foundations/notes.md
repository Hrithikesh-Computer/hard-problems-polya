# PyTorch Foundations

- Platform / link: Own PyTorch learning track
- Difficulty: Advanced deep learning systems

## Understand

- Unknown: Train and compare MLP, CNN, RNN, and transformer components with one reproducible harness.
- Given: Synthetic datasets, PyTorch tensors, losses, optimizers, and device selection.
- Edge cases: CPU/GPU mismatch, nondeterministic kernels, exploding gradients, empty batches, NaN losses.

## Plan

- Baseline: NumPy implementations already in the repository.
- Framework implementation: PyTorch Dataset, DataLoader, model, optimizer, loop, and metrics.
- Key insight: The training harness must enforce a fixed seed, report gradient norms, and save reproducible experiment configuration.
