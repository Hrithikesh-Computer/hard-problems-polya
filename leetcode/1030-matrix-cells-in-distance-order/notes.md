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

## Examples

### Example 1

```text
Input:  rows = 1, cols = 2, rCenter = 0, cCenter = 0
Output: [[0,0],[0,1]]
```

The Manhattan distances are `0` and `1`, so the centre is followed by the
only remaining cell.

### Example 2

```text
Input:  rows = 2, cols = 2, rCenter = 0, cCenter = 1
Output: [[0,1],[0,0],[1,1],[1,0]]
```

The distance table is:

```text
1 0
2 1
```

The cells at distance `1` are `(0,0)` and `(1,1)`, while `(1,0)` is at
distance `2`. Either order for tied cells is valid.

### Example 3

```text
Input:  rows = 2, cols = 3, rCenter = 1, cCenter = 2
Output: [[1,2],[0,2],[1,1],[0,1],[1,0],[0,0]]
```

The distance table is:

```text
3 2 1
2 1 0
```

The result groups cells at distances `0, 1, 2, 3` in that order:

```text
0 -> (1,2)
1 -> (0,2), (1,1)
2 -> (0,1), (1,0)
3 -> (0,0)
```

### Example 4

```text
Input:  rows = 3, cols = 1, rCenter = 1, cCenter = 0
Output: [[1,0],[0,0],[2,0]]
```

This is a one-column grid. The distances are `1, 0, 1`, so the two cells at
distance `1` may be returned in either order after `(1,0)`.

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

Both ranking approaches preserve correctness:

| Approach | Time | Extra space | Tie behavior |
|---|---|---|---|
| Generate, sort | `O(R*C log(R*C))` | `O(R*C)` | Any tie order |
| Distance buckets / BFS | `O(R*C)` | `O(R*C)` | Neighbor order may vary |

## Related Problems

- [LeetCode 296: Best Meeting Point](../0296-best-meeting-point/notes.md) — chooses a location minimizing the sum of Manhattan distances.
- [LeetCode 1779: Find Nearest Point That Has Same X or Y Coordinate](../1779-find-nearest-point-that-has-same-x-or-y-coordinate/notes.md) — selects the nearest eligible point under Manhattan distance.
- [LeetCode 973: K Closest Points to Origin](../0973-k-closest-points-to-origin/notes.md) — ranks points by Euclidean distance from a fixed point.
