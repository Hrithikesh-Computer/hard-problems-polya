# Find Nearest Point That Has Same X or Y Coordinate

- Platform / link: [LeetCode 1779](https://leetcode.com/problems/find-nearest-point-that-has-same-x-or-y-coordinate/)
- Difficulty (site rating): Easy

## Introduction

Choose the nearest point to a reference location, but only among points sharing its x- or y-coordinate.

## Use-Case Story

A dispatcher has a reference location and a list of available service points.
Only points on the same horizontal or vertical line are reachable for this
request, so the dispatcher chooses the nearest eligible one.

## Problem Statement

- **Inputs / data:** A reference point `(x, y)` and a list of candidate coordinates.
- **Required result / objective:** Return the index of the closest eligible point, or `-1` if none exists.
- **Constraints / evaluation criteria:** A point is eligible when its x-coordinate or y-coordinate matches the reference; distance is Manhattan distance.

## Visualized

For reference `(3,4)` and candidates `[[1,2], [3,1], [2,4], [2,3]]`,
`[1,2]` is ineligible, `[3,1]` is eligible at distance `3`, `[2,4]` is
eligible at distance `1`, and `[2,3]` is ineligible. The nearest eligible
candidate is at index `2`.

## 1. Understand

- **Unknown:** The index of the nearest eligible point.
- **Given / data:** A fixed reference point and candidate points.
- **Condition / constraints:** Filter by coordinate match before comparing `|px - x| + |py - y|`.
- **In my own words:** Minimize Manhattan distance subject to a feasibility condition.
- **Edge cases:** No eligible point, a candidate equal to the reference, ties resolved by the smallest index.

## 2. Plan

- **Brute force:** Scan every point and track the closest eligible one.
- **Key insight:** Feasibility and objective are separate: first test eligibility, then compute distance.

## 3. Carry Out

- Scan candidates in index order.
- Ignore points matching neither coordinate.
- Keep the eligible point with minimum Manhattan distance; preserve the earliest index on a tie.

## Related Problems

- [LeetCode 1030: Matrix Cells in Distance Order](../1030-matrix-cells-in-distance-order/notes.md) — orders all feasible grid cells by Manhattan distance.
- [LeetCode 296: Best Meeting Point](../0296-best-meeting-point/notes.md) — minimizes the sum of Manhattan distances to a chosen location.
- [LeetCode 317: Shortest Distance from All Buildings](../0317-shortest-distance-from-all-buildings/notes.md) — changes direct Manhattan distance to obstacle-aware grid path distance.
