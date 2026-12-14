# Minimum Height Trees

- Platform / link: [LeetCode 310](https://leetcode.com/problems/minimum-height-trees/)
- Difficulty (site rating): Medium

## Introduction

Choose root nodes for an undirected tree so that the resulting tree height is as small as possible.

## Use-Case Story

A team models its connected network as a tree and wants to choose a central
node as its root. The root should minimize the greatest number of links from it
to any other node.

## Problem Statement

- **Inputs / data:** A tree with `n` nodes and its undirected edges.
- **Required result / objective:** Return all roots that produce minimum height.
- **Constraints / evaluation criteria:** The graph is connected and acyclic; there can be one or two optimal roots.

## 1. Understand

- **Unknown:** The tree root or roots with minimum height.
- **Given / data:** An undirected tree.
- **Condition / constraints:** Rooting at a node gives height equal to its maximum distance to any node.
- **In my own words:** Find the tree centre(s), which minimize maximum distance (eccentricity).
- **Edge cases:** One node, a two-node tree, a path with one or two middle nodes, a star.

## 2. Plan

- **Brute force:** Root at every node and compute the maximum depth.
- **Key insight:** Repeatedly remove leaves; the last one or two remaining nodes are the tree centres.

## 3. Carry Out

- Initialize the current leaves as degree-one nodes.
- Remove each layer of leaves and update neighboring degrees.
- Stop when at most two nodes remain.

## Related Problems

- [LeetCode 834: Sum of Distances in Tree](../0834-sum-of-distances-in-tree/notes.md) — minimizes the sum of distances rather than the maximum.
- [LeetCode 1515: Best Position for a Service Centre](../1515-best-position-for-a-service-centre/notes.md) — minimizes a sum of Euclidean distances in continuous space.
- [LeetCode 317: Shortest Distance from All Buildings](../0317-shortest-distance-from-all-buildings/notes.md) — chooses a grid location by minimizing total path distance.
