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

## Understand

- Unknown: Select an architecture under an accuracy/computation tradeoff.
- Given: Searchable layer operations, model-size constraints, validation budget.
- Conditions: Penalize latency/parameters and avoid comparing architectures with different training budgets.
- Edge cases: disconnected graphs, invalid dimensions, duplicated operations, search reward hacking.

## Plan

- Simplest case: Search among ReLU/skip/linear blocks for a tiny MLP.
- Brute force: enumerate all small architectures.
- Key insight: early stopping and Pareto-optimal comparisons reduce cost while avoiding a pure parameter-count proxy.
