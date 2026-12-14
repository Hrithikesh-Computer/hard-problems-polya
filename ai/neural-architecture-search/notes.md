# Neural Architecture Search

- Platform / link: Own AI systems project
- Difficulty: Advanced AI and optimization

## Introduction

The task is: Select an architecture under an accuracy/computation tradeoff.

## Use-Case Story

An engineer must deploy a model on a device with a strict latency or compute budget. They compare candidate architectures to find one that meets the resource limit while retaining useful accuracy.

## Problem Statement

- **Inputs / data:** Searchable layer operations, model-size constraints, validation budget.
- **Required result / objective:** Select an architecture under an accuracy/computation tradeoff.
- **Constraints / evaluation criteria:** Penalize latency/parameters and avoid comparing architectures with different training budgets.

## Visualized

Suppose two candidates are trained for the same budget: A has validation
accuracy `0.90` and latency `8 ms`; B has accuracy `0.92` and latency `15 ms`.
Under a `10 ms` limit, A is feasible and B is not, despite B's higher accuracy.
If the limit were `20 ms`, neither candidate dominates the other on accuracy
and latency alone, so the tradeoff or explicit search score must decide.

## Understand

- Unknown: Select an architecture under an accuracy/computation tradeoff.
- Given: Searchable layer operations, model-size constraints, validation budget.
- Conditions: Penalize latency/parameters and avoid comparing architectures with different training budgets.
- Edge cases: disconnected graphs, invalid dimensions, duplicated operations, search reward hacking.

## Plan

- Simplest case: Search among ReLU/skip/linear blocks for a tiny MLP.
- Brute force: enumerate all small architectures.
- Key insight: early stopping and Pareto-optimal comparisons reduce cost while avoiding a pure parameter-count proxy.
