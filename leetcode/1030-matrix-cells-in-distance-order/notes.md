# Matrix Cells in Distance Order

- Platform / link: [LeetCode 1030](https://leetcode.com/problems/matrix-cells-in-distance-order/)
- Difficulty (site rating): Easy

## Introduction

Order every cell in a rectangular grid by its Manhattan distance from a given centre cell.

## Use-Case Story

A grid search starts from a designated cell and wants to consider all other
cells from nearest to farthest by horizontal and vertical steps. The order of
cells at equal distance does not matter.

## Problem Statement

- **Inputs / data:** Grid dimensions `rows`, `cols`, and a valid centre coordinate `(rCenter, cCenter)`.
- **Required result / objective:** Return all cell coordinates in nondecreasing Manhattan-distance order.
- **Constraints / evaluation criteria:** Every grid cell must appear once; cells tied in distance may appear in any order.

## Visualized

For a `2 × 3` grid centered at `(0,1)`, Manhattan distances are:

```text
1 0 1
2 1 2
```

One valid order is `[(0,1), (0,0), (0,2), (1,1), (1,0), (1,2)]`; the cells
appear once, with distances `0, 1, 1, 1, 2, 2`.

## 1. Understand

- **Unknown:** An ordering of all grid coordinates.
- **Given / data:** A fixed centre cell and the grid bounds.
- **Condition / constraints:** Distance is `|r - rCenter| + |c - cCenter|`.
- **In my own words:** Rank feasible locations by Manhattan distance from a fixed point.
- **Edge cases:** A one-cell grid, rectangular grids, many equal-distance cells.

## 2. Plan

- **Brute force:** Generate every coordinate, compute its distance, and sort.
- **Key insight:** The centre is fixed and only ranking is required; this is not a centre-optimization problem.

## 3. Carry Out

- Enumerate all cells and compute their Manhattan distances.
- Sort by distance; any tie order is valid.

## Related Problems

- [LeetCode 296: Best Meeting Point](../0296-best-meeting-point/notes.md) — chooses a location minimizing the sum of Manhattan distances.
- [LeetCode 1779: Find Nearest Point That Has Same X or Y Coordinate](../1779-find-nearest-point-that-has-same-x-or-y-coordinate/notes.md) — selects the nearest eligible point under Manhattan distance.
- [LeetCode 973: K Closest Points to Origin](../0973-k-closest-points-to-origin/notes.md) — ranks points by Euclidean distance from a fixed point.
