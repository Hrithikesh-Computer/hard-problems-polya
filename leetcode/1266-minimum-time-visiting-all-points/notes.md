# Minimum Time Visiting All Points

- Platform / link: [LeetCode 1266](https://leetcode.com/problems/minimum-time-visiting-all-points/)
- Difficulty (site rating): Easy

## Introduction

Visit a sequence of 2D points as quickly as possible when each second permits a horizontal, vertical, or diagonal unit move.

## Use-Case Story

A robot must visit checkpoints in a specified order on a grid. Each second it
can move one unit horizontally, vertically, or diagonally, and the goal is to
find the shortest total time.

## Problem Statement

- **Inputs / data:** An ordered list of integer points in a 2D plane.
- **Required result / objective:** Minimum time to visit the points in order.
- **Constraints / evaluation criteria:** In one second, each coordinate can change by at most one unit.

## Visualized

From `(1,1)` to `(3,4)`, both coordinates can move together for `2` seconds,
then the remaining vertical distance takes `1` second; the segment costs
`max(|3-1|, |4-1|) = 3`. From `(3,4)` to `(-1,0)` costs
`max(4,4) = 4`, so the ordered route takes `7` seconds total.

## 1. Understand

- **Unknown:** The total number of seconds.
- **Given / data:** Consecutive target points and allowed eight-direction movement.
- **Condition / constraints:** A diagonal move changes both coordinates at once.
- **In my own words:** Sum the minimum travel time between consecutive points.
- **Edge cases:** Identical consecutive points, horizontal/vertical segments, equal coordinate differences.

## 2. Plan

- **Brute force:** Simulate moves between each pair of points.
- **Key insight:** Between two points, the minimum time is `max(|dx|, |dy|)`, the Chebyshev distance.

## 3. Carry Out

- For each consecutive pair, compute the maximum of the absolute x and y differences.
- Sum these times.

## Related Problems

- [LeetCode 296: Best Meeting Point](../0296-best-meeting-point/notes.md) — uses Manhattan distance for one meeting location.
- [LeetCode 973: K Closest Points to Origin](../0973-k-closest-points-to-origin/notes.md) — ranks points by Euclidean distance.
- [LeetCode 1515: Best Position for a Service Centre](../1515-best-position-for-a-service-centre/notes.md) — minimizes a sum of Euclidean distances.
