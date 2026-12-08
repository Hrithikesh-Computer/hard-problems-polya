# Bayesian Hyperparameter Optimization

- Platform / link: Own AI/optimization project
- Difficulty: Advanced ML systems

## Introduction

The task is: Find hyperparameters with fewer evaluations than grid/random search.

## Use-Case Story

A researcher has a limited compute budget and each model training run takes a long time. They use results from previous trials to choose the next promising hyperparameter setting instead of searching every combination blindly.

## Problem Statement

- **Inputs / data:** A configurable machine-learning objective and a bounded search space.
- **Required result / objective:** Find hyperparameters with fewer evaluations than grid/random search.
- **Constraints / evaluation criteria:** Balance exploration and exploitation; handle noisy and integer/categorical values.

## Understand

- Unknown: Find hyperparameters with fewer evaluations than grid/random search.
- Given: A configurable machine-learning objective and a bounded search space.
- Conditions: Balance exploration and exploitation; handle noisy and integer/categorical values.
- Edge cases: noise, invalid combinations, flat objective, high dimensionality.

## Plan

- Simplest case: one-dimensional quadratic objective with Gaussian noise.
- Brute force: dense grid search.
- Key insight: fit a surrogate to observations and choose points by expected improvement or upper-confidence bound.
