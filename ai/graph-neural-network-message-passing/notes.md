# Graph Neural Network Message Passing

- Platform / link: Own AI/graph mini-project
- Difficulty: Advanced graph learning

## Introduction

The task is: Learn node or graph-level predictions by propagating neighbor information.

## Use-Case Story

A network analyst wants to label a node using both its own attributes and its neighbors. Message passing lets information travel along links before the model makes a node- or graph-level prediction.

## Problem Statement

- **Inputs / data:** Graph adjacency, node features, and optional labels.
- **Required result / objective:** Learn node or graph-level predictions by propagating neighbor information.
- **Constraints / evaluation criteria:** Preserve permutation equivariance and compare neighbor aggregation choices.

## Understand

- Unknown: Learn node or graph-level predictions by propagating neighbor information.
- Given: Graph adjacency, node features, and optional labels.
- Conditions: Preserve permutation equivariance and compare neighbor aggregation choices.
- Edge cases: isolated nodes, directed edges, duplicate edges, disconnected components.

## Plan

- Simplest case: Two-node path graph with constant features.
- Brute force: Full graph feature flattening for small graphs.
- Key insight: Repeated permutation-invariant neighbor aggregation gives GNNs a locality-based receptive field.
