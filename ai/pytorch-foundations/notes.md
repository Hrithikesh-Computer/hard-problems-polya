# PyTorch Foundations

- Platform / link: Own PyTorch learning track
- Difficulty: Advanced deep learning systems

## Introduction

The task is: Train and compare MLP, CNN, RNN, and transformer components with one reproducible harness.

## Use-Case Story

A research group wants to compare several neural architectures without changing the data split, seed, optimizer setup, or reporting process each time. A shared harness makes differences between runs easier to attribute and reproduce.

## Problem Statement

- **Inputs / data:** Synthetic datasets, PyTorch tensors, losses, optimizers, and device selection.
- **Required result / objective:** Train and compare MLP, CNN, RNN, and transformer components with one reproducible harness.
- **Constraints / evaluation criteria:** The module tests local PyTorch tensor/model behavior only; model, dataset, optimizer, device, and benchmark targets are explicitly documented in the project scope.

## Visualized

For a batch of `8` grayscale `28 × 28` images, a flattened MLP input has shape
`(8, 784)`, while a convolutional model receives `(8, 1, 28, 28)` in
batch-channel-height-width order. Keeping the same batch and train/validation
split while changing the model makes this a more controlled comparison; it
does not imply either architecture will score better.

## Understand

- Unknown: Train and compare MLP, CNN, RNN, and transformer components with one reproducible harness.
- Given: Synthetic datasets, PyTorch tensors, losses, optimizers, and device selection.
- Edge cases: CPU/GPU mismatch, nondeterministic kernels, exploding gradients, empty batches, NaN losses.

## Plan

- Baseline: NumPy implementations already in the repository.
- Framework implementation: PyTorch Dataset, DataLoader, model, optimizer, loop, and metrics.
- Key insight: The training harness must enforce a fixed seed, report gradient norms, and save reproducible experiment configuration.
