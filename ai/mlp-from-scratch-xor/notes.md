# MLP from Scratch: XOR and Hidden Representations

- Platform / link: Own foundational deep-learning project
- Difficulty: Intermediate deep learning

## Introduction

The task is: Learn a nonlinear decision boundary using only NumPy-style operations.

## Problem Statement

- **Inputs / data:** Two-dimensional binary samples with XOR labels.
- **Required result / objective:** Learn a nonlinear decision boundary using only NumPy-style operations.
- **Constraints / evaluation criteria:** Derive forward, loss, backpropagation, and gradient descent by hand.

## Understand

- Unknown: Learn a nonlinear decision boundary using only NumPy-style operations.
- Given: Two-dimensional binary samples with XOR labels.
- Conditions: Derive forward, loss, backpropagation, and gradient descent by hand.
- Edge cases: XOR sign changes, duplicated labels, all-positive or all-negative batches.

## Plan

- Simplest case: AND/OR linear classifier.
- Brute force: Enumerate weight sign patterns or use exhaustive grid search for tiny networks.
- Key insight: XOR is not linearly separable, but one hidden ReLU/tanh layer creates a non-linear boundary.
