# Shortest Distance from All Buildings

- Platform / link: [LeetCode 317](https://leetcode.com/problems/shortest-distance-from-all-buildings/)
- Difficulty (site rating): Hard

## Introduction

Choose empty land in a city grid that minimizes the total walking distance to all buildings, while walls and buildings constrain possible paths.

## Use-Case Story

A city planner is considering empty grid cells for a new facility. Residents
are represented by buildings, and walking routes must avoid walls and passable
buildings, so the planner compares actual grid-path distances from each
candidate cell.

## Problem Statement

- **Inputs / data:** A grid containing empty land, buildings, and obstacles.
- **Required result / objective:** Return the minimum sum of shortest-path distances from one empty cell to every building, or `-1` if no such cell exists.
- **Constraints / evaluation criteria:** Movement is between adjacent grid cells; obstacles and buildings block paths.

## 1. Understand

- **Unknown:** The best reachable empty cell and its total distance.
- **Given / data:** Building positions and traversable or blocked cells.
- **Condition / constraints:** Distances are grid path lengths, not direct Euclidean distances.
- **In my own words:** Find one feasible meeting cell minimizing the sum of graph distances.
- **Edge cases:** Buildings separated by obstacles, no cell reachable from all buildings, one building.

## 2. Plan

- **Brute force:** Run a shortest-path search from each candidate empty cell to every building.
- **Key insight:** Run BFS from each building and accumulate distances only for empty cells reachable from all buildings.

## 3. Carry Out

- For each building, run BFS through empty cells.
- Accumulate each visited cell's distance and count how many buildings reach it.
- Return the smallest accumulated distance among cells reached by every building.

## Related Problems

- [LeetCode 296: Best Meeting Point](../0296-best-meeting-point/notes.md) — one meeting location under direct Manhattan distance without obstacles.
- [LeetCode 1779: Find Nearest Point That Has Same X or Y Coordinate](../1779-find-nearest-point-that-has-same-x-or-y-coordinate/notes.md) — Manhattan distance with an eligibility constraint.
- [LeetCode 973: K Closest Points to Origin](../0973-k-closest-points-to-origin/notes.md) — ranks by straight-line distance to a fixed point.
- [LeetCode 1515: Best Position for a Service Centre](../1515-best-position-for-a-service-centre/notes.md) — optimizes a continuous centre under Euclidean distance.
