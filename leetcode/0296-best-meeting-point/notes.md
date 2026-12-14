# Best Meeting Point

- Platform / link: [LeetCode 296](https://leetcode.com/problems/best-meeting-point/)
- Difficulty (site rating): Hard

## Introduction

Choose a meeting location for people represented by homes in a 2D grid, minimizing their total travel distance.

## Use-Case Story

A group is choosing a place to meet in a city laid out as a grid. Each home is
one starting point, and the group wants a grid location that minimizes the sum
of everyone's horizontal and vertical travel.

## Problem Statement

- **Inputs / data:** A rectangular grid whose cells indicate empty locations or homes.
- **Required result / objective:** The minimum sum of Manhattan distances from all homes to one meeting point.
- **Constraints / evaluation criteria:** The grid is binary; the meeting point is a grid location.

## Visualized

Start with a less regular grid so repeated rows and an even number of homes are both
visible:

```text
  0 1 2 3 4 5 6 7
0 . H . . . . H .
1 . . . H . . . .
2 . . . . . . . .
3 H . . . . . . H
4 . . . . . . . .
5 . . H . . . . .
6 . . . . H H . .
```

As we scan the grid, each home contributes one row coordinate and one column
coordinate. For these eight homes, the lists are:

```text
rows:    [0, 0, 1, 3, 3, 5, 6, 6]
columns: [1, 6, 3, 0, 7, 2, 4, 5]
```

The minimum and maximum tell us the coordinate ranges—rows `0` to `6` and columns
`0` to `7`—but they do not tell us where the best meeting point is. To find that,
sort each list and use its middle value(s):

```text
sorted rows:    [0, 0, 1, 3, 3, 5, 6, 6] -> middle values 3, 3
sorted columns: [0, 1, 2, 3, 4, 5, 6, 7] -> middle values 3, 4
```

Why can we choose each coordinate separately? Manhattan distance is the sum of an
independent row distance and column distance:

```text
distance((r1, c1), (r2, c2)) = |r1 - r2| + |c1 - c2|
```

So we choose row `3`. For columns, either `3` or `4` minimizes the total: with an
even number of homes, every value between the two middle coordinates has the same
minimum absolute-distance cost. Both are valid grid columns, so `(3, 3)` and
`(3, 4)` are optimal meeting points.

For example, at `(3, 3)`, sum the row distances and column distances separately:

```text
row cost:    3 + 3 + 2 + 0 + 0 + 2 + 3 + 3 = 16
column cost: 2 + 3 + 0 + 3 + 4 + 1 + 1 + 2 = 16
total travel: 16 + 16 = 32
```

This works because, along one coordinate, moving the meeting point toward the
middle reduces the distance for homes on one side while increasing it for homes on
the other. The median balances those changes and minimizes the total.

## 1. Understand

- **Unknown:** The minimum total distance.
- **Given / data:** Home coordinates `(row, column)`.
- **Condition / constraints:** Distance is `|row1 - row2| + |column1 - column2|`.
- **In my own words:** Minimize total absolute distance in two coordinates.
- **Edge cases:** One home, repeated rows or columns, even numbers of homes.

## 2. Plan

- **Brute force:** Evaluate the total distance at every grid location.
- **Key insight:** Manhattan distance separates into independent row and column costs; choose a median row and a median column.

## 3. Carry Out

- Collect home row coordinates and column coordinates.
- Find a median for each list and sum the corresponding absolute distances.
- Each coordinate list is a 1D instance of the median-minimizes-absolute-distance problem.

## Related Problems

- [LeetCode 462: Minimum Moves to Equal Array Elements II](../0462-minimum-moves-to-equal-array-elements-ii/notes.md) — the 1D absolute-distance case.
- [LeetCode 2033: Minimum Operations to Make a Uni-Value Grid](../2033-minimum-operations-to-make-a-uni-value-grid/notes.md) — a grid problem where a step-size constraint restricts valid target values.
- [LeetCode 1478: Allocate Mailboxes](../1478-allocate-mailboxes/notes.md) — multiple centres with a 1D absolute-distance objective.
- [LeetCode 1030: Matrix Cells in Distance Order](../1030-matrix-cells-in-distance-order/notes.md) — orders grid cells by Manhattan distance from a fixed point.
- [LeetCode 1779: Find Nearest Point That Has Same X or Y Coordinate](../1779-find-nearest-point-that-has-same-x-or-y-coordinate/notes.md) — minimizes Manhattan distance over eligible points.
- [LeetCode 973: K Closest Points to Origin](../0973-k-closest-points-to-origin/notes.md) — uses Euclidean distance to a fixed point, unlike this optimization over the meeting point.
- [LeetCode 1266: Minimum Time Visiting All Points](../1266-minimum-time-visiting-all-points/notes.md) — contrasts Manhattan distance with Chebyshev distance.
- [LeetCode 1515: Best Position for a Service Centre](../1515-best-position-for-a-service-centre/notes.md) — replaces Manhattan distance with Euclidean distance, coupling the coordinates.
- [LeetCode 317: Shortest Distance from All Buildings](../0317-shortest-distance-from-all-buildings/notes.md) — adds obstacles and uses grid-path distance instead of direct Manhattan distance.
