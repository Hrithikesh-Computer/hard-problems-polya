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
- **Constraints / evaluation criteria:** The graph is connected and acyclic, with `n - 1` edges; there can be one or two optimal roots.

## 1. Understand

- **Unknown:** The tree root or roots with minimum height.
- **Given / data:** An undirected tree.
- **Condition / constraints:** Rooting at a node gives height equal to its maximum distance to any node; distances count edges.
- **In my own words:** Find the tree centre(s), which minimize maximum distance (eccentricity), not the sum of distances.
- **Edge cases:** One node, a two-node tree, a path with one or two middle nodes, a star.

## 2. Plan

- **Brute force:** Try every node as root, run a traversal to find its maximum distance to any node, then choose the smallest height. This takes `O(n^2)` time.
- **Key insight:** A minimum-height root is the midpoint of a longest path (a diameter). Repeatedly remove all current leaves; the last one or two nodes are that midpoint.
- **Why not use a centroid?** A centroid balances the number of nodes in components; this problem minimizes the greatest distance. They are different notions of centre.

For a tree with more than two nodes, diameter endpoints are leaves. Removing one layer of leaves trims the ends of every longest path but preserves its middle. Continue until only the midpoint node or midpoint pair remains.

## Example

Consider this 13-node tree with a diameter of eight edges and branches of
different lengths:

```text
0---1---2---3---4---5---6---7---8
        |   |       |
        9   11      12
        |
        10
```

The edges are `[[0,1], [1,2], [2,3], [3,4], [4,5], [5,6], [6,7], [7,8],
[2,9], [9,10], [3,11], [5,12]]`. Peel the leaves one layer at a time:

```text
Start:      leaves [0, 8, 10, 11, 12]
After 1:    leaves [1, 7, 9]
After 2:    leaves [2, 6]
After 3:    leaves [3, 5]
Remaining:  [4]
```

Node `4` is the only remaining centre, so it is the minimum-height root.
The farthest nodes from `4` are four edges away, giving height `4`; the answer
is `[4]`.

### Example with two centres

Now take a tree whose diameter has seven edges, so its midpoint lies between
two nodes:

```text
0---1---2---3---4---5---6---7
        |           |
        8           9
```

Its edges are `[[0,1], [1,2], [2,3], [3,4], [4,5], [5,6], [6,7],
[2,8], [5,9]]`. Leaf removal proceeds in two layers:

```text
Start:      leaves [0, 7, 8, 9]
After 1:    leaves [1, 6]
After 2:    leaves [2, 5]
Remaining:  [3, 4]
```

Both remaining nodes are centres. Rooting at either gives height `4`, so the
answer is `[3, 4]`.

## 3. Carry Out

Build an adjacency list and record each node's degree. A leaf has degree `1`.
Keep the current leaves in a queue, and process a whole layer at a time:

```text
if n == 1:
    return [0]

leaves = queue of every node whose degree is 1
remaining = n

while remaining > 2:
    layer_size = number of nodes currently in leaves
    remaining -= layer_size

    repeat layer_size times:
        leaf = remove the front of leaves
        for each neighbor of leaf:
            degree[neighbor] -= 1
            if degree[neighbor] == 1:
                append neighbor to leaves

return all nodes still in leaves
```

The fixed `layer_size` matters: newly discovered leaves belong to the next
round and must not be removed in the current round. The `n == 1` case is
necessary because a one-node tree has no degree-one leaves. A two-node tree
starts with both nodes as leaves, so both are returned.

### Why the leaf-peeling algorithm is correct

The height rooted at a node is the greatest distance from it to any node. In a
tree, the node or two adjacent nodes halfway along a diameter minimize this
greatest distance. A diameter's endpoints are leaves; peeling one complete
leaf layer removes one edge from each end while keeping its midpoint. Repeating
this step therefore removes nodes that cannot be minimum-height roots and
preserves the centre(s). When at most two nodes remain, they are exactly the
minimum-height roots.

## 4. Look Back

- **Time:** `O(n)`. Each node enters and leaves the leaf queue at most once;
  each edge is considered only a constant number of times.
- **Space:** `O(n)` for the adjacency list, degree array, and leaf queue.
- **Edge cases:** Return `[0]` for one node; two nodes are both centres. A star
  peels to its hub, while a path peels to its middle node or adjacent pair.
- **Alternative:** Run a traversal from every node and choose the smallest
  maximum distance. This is simpler to reason about but takes `O(n^2)` time.

## Related Problems

- [LeetCode 834: Sum of Distances in Tree](../0834-sum-of-distances-in-tree/notes.md) — minimizes the sum of distances rather than the maximum.
- [LeetCode 1515: Best Position for a Service Centre](../1515-best-position-for-a-service-centre/notes.md) — minimizes a sum of Euclidean distances in continuous space.
- [LeetCode 317: Shortest Distance from All Buildings](../0317-shortest-distance-from-all-buildings/notes.md) — chooses a grid location by minimizing total path distance.
