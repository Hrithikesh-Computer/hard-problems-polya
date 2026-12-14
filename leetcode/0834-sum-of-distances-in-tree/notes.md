# Sum of Distances in Tree

- Platform / link: [LeetCode 834](https://leetcode.com/problems/sum-of-distances-in-tree/)
- Difficulty (site rating): Hard

## Introduction

For every node in a tree, calculate the sum of its graph distances to all other nodes.

## Use-Case Story

A network analyst wants to compare every node as a possible meeting or service
hub. For each node, the analyst totals the number of links along the unique
paths to all other nodes.

## Problem Statement

- **Inputs / data:** An undirected tree with `n` nodes labeled from `0` to `n - 1`.
- **Required result / objective:** Return an array where each entry is the total distance from that node to all other nodes.
- **Constraints / evaluation criteria:** The graph is connected and has `n - 1` edges; distances count edges on the unique path.

## Visualized

For edges `[[0,1], [0,2], [2,3]]`, node `0` has distances `1, 1, 2` to the
other nodes, totaling `4`. Node `1` has distances `1, 2, 3`, totaling `6`;
similarly, nodes `2` and `3` total `4` and `6`. The returned array is
`[4, 6, 4, 6]`.

## 1. Understand

- **Unknown:** The total distance cost for every possible tree-node location.
- **Given / data:** A tree and its unique paths.
- **Condition / constraints:** The objective is a sum of distances, not the maximum distance.
- **In my own words:** Evaluate every tree vertex as a possible facility location under tree distance.
- **Edge cases:** One node, a path, a star, balanced and unbalanced trees.

## 2. Plan

- **Brute force:** Run a traversal from every node and sum its distances, costing `O(n^2)`.
- **Key insight:** A postorder traversal computes subtree sizes and one root's cost; rerooting updates the cost across each edge in constant time.

## 3. Carry Out

- Root the tree and compute subtree sizes and the sum of distances from the root.
- For an edge from parent to child, moving the root across it decreases the distance to the child's subtree by one per node and increases the distance to all other nodes by one.
- Reroot to compute every node's total in `O(n)`.
- The node with the smallest total is a tree-metric analogue of a geometric median.

## Related Problems

- [LeetCode 310: Minimum Height Trees](../0310-minimum-height-trees/notes.md) — finds tree centres minimizing the maximum distance.
- [LeetCode 317: Shortest Distance from All Buildings](../0317-shortest-distance-from-all-buildings/notes.md) — sums shortest-path distances over grid locations.
- [LeetCode 1515: Best Position for a Service Centre](../1515-best-position-for-a-service-centre/notes.md) — minimizes a sum of Euclidean distances in the plane.
