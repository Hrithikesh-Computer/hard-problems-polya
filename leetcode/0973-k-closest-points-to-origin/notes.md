# K Closest Points to Origin

- Platform / link: [LeetCode 973](https://leetcode.com/problems/k-closest-points-to-origin/)
- Difficulty (site rating): Medium

## Introduction

Select the points with the smallest straight-line distances to a fixed location, the origin.

## Use-Case Story

A mapping tool is given coordinates for several locations and a fixed reference
at `(0, 0)`. It needs to display the `k` locations closest to that reference,
without requiring a particular order among the selected points.

## Problem Statement

- **Inputs / data:** 2D points and an integer `k`.
- **Required result / objective:** Return the `k` points closest to `(0, 0)` by Euclidean distance.
- **Constraints / evaluation criteria:** `1 <= k <= number of points`; points may be returned in any order.

## Examples

### Example 1

```text
Input:  points = [[1,3],[3,3],[5,-1],[-2,4]], k = 3
Output: [[1,3],[3,3],[-2,4]]
```

The squared distances are:

```text
[1,3]  -> 1 + 9 = 10
[3,3]  -> 9 + 9 = 18
[5,-1] -> 25 + 1 = 26
[-2,4] -> 4 + 16 = 20
```

The three smallest are `10`, `18`, and `20`, corresponding to
`[1,3]`, `[-2,4]`, and `[3,3]` in any order.

### Example 2

```text
Input:  points = [[1,3],[-2,2],[2,-2]], k = 2
Output: [[-2,2],[2,-2]]
```

The squared distances are `10`, `8`, and `8`. The first point is farthest,
while `[-2,2]` and `[2,-2]` tie for the closest:

```text
10 -> [1,3]
8  -> [-2,2]
8  -> [2,-2]
```

Either order of the tied points is valid.

### Example 3

```text
Input:  points = [[0,0],[1,-1],[2,2],[0,3]], k = 1
Output: [[0,0]]
```

The squared distances are `0`, `2`, `8`, and `9`. The point at the origin has
distance zero and must be the closest point.

### Example 4

```text
Input:  points = [[3,1],[-1,3]], k = 2
Output: [[3,1],[-1,3]]
```

Both squared distances are `10`:

```text
[3,1]  -> 9 + 1 = 10
[-1,3] -> 1 + 9 = 10
```

Because `k` equals the number of points, both points are returned. Their tie
may be reported in either order.

## Visualized

For points `[[1, 3], [-2, 2]]`, their squared distances from the origin are
`1² + 3² = 10` and `(-2)² + 2² = 8`. With `k = 1`, the closest point is
`[-2, 2]`; comparing squared distances avoids computing square roots.

## 1. Understand

- **Unknown:** The subset of `k` closest points.
- **Given / data:** Coordinates of points and a fixed reference point.
- **Condition / constraints:** Compare squared distances `x*x + y*y`; square roots are unnecessary for ranking.
- **In my own words:** Rank points by distance to a centre whose location is already fixed.
- **Edge cases:** `k = 1`, `k` equals the point count, ties in distance, points at the origin.

## 2. Plan

- **Brute force:** Compute distances, sort all points, and take the first `k`.
- **Key insight:** This is a fixed-centre selection problem, unlike finding a centre that minimizes total distance.

## 3. Carry Out

- Use sorting as a baseline, or use a heap/quickselect when only the closest `k` are needed.
- Compare this fixed-origin objective with the unknown-centre objective in LeetCode 1515.

## Related Problems

- [LeetCode 296: Best Meeting Point](../0296-best-meeting-point/notes.md) — minimizes Manhattan distances to a chosen meeting location.
- [LeetCode 1030: Matrix Cells in Distance Order](../1030-matrix-cells-in-distance-order/notes.md) — ranks points by Manhattan distance to a fixed centre.
- [LeetCode 1266: Minimum Time Visiting All Points](../1266-minimum-time-visiting-all-points/notes.md) — uses Chebyshev rather than Euclidean distance.
- [LeetCode 1515: Best Position for a Service Centre](../1515-best-position-for-a-service-centre/notes.md) — the centre itself is unknown and minimizes a sum of Euclidean distances.
- [LeetCode 317: Shortest Distance from All Buildings](../0317-shortest-distance-from-all-buildings/notes.md) — uses shortest-path distance in a grid rather than straight-line distance.
