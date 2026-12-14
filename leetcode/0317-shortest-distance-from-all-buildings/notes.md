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

## Visualized

Consider this small grid, where `B` is a building and `#` is an obstacle:

```text
  0 1 2
0 B . #
1 . # .
2 . . B
```

The result is not the midpoint in Euclidean coordinates. It is the cell that
minimizes actual walking distances through the open cells. Run BFS outward
from each building:

```text
From (0, 0), distances to reachable empty cells:
  0 1 2
0 B 1 #
1 1 # ∞
2 2 3 B

From (2, 2), distances to reachable empty cells:
  0 1 2
0 B 5 #
1 3 # 1
2 2 1 B
```

`B` marks a building and `∞` an empty cell unreachable from that source.

For example, `(1, 0)` is reached from both buildings:

```text
distance((1, 0), (0, 0)) = 1
distance((1, 0), (2, 2)) = 3
total = 1 + 3 = 4
```

Other equally valid empty cells have total distance `4`, including `(2, 0)` and
`(2, 1)`. Therefore the minimum is `4`.

This example also shows why the obstacle matters: `(1, 1)` is a wall and cannot
be a meeting location, and it cannot be used on a walking route. Reaching the
same empty cell from one building does not help unless it is reachable from every
building, so the final candidate check counts and sums only shared reachability.

As a second example, consider a completely separated building:

```text
  0 1 2
0 B # .
1 . # .
2 . # B
```

The building at `(0, 0)` can reach only the left column, while the building at
`(2, 2)` can reach only the right column. There is no empty cell reachable from
both buildings, so the answer is `-1`. This is the disconnected-components edge
case: even though each building has nearby empty land, no common candidate exists.

As a third example, consider a grid with only one building:

```text
  0 1 2
0 B . .
1 . . .
```

Every empty cell is reachable from the only building. The building itself is
not a candidate, and the closest empty cell is `(0, 1)`, at distance `1`, so
the answer is `1`.

For a more complicated example, use three buildings and an interior wall:

```text
  0 1 2 3 4
0 B . # . B
1 . . . . .
2 . . B . .
```

The middle-row cell `(1, 2)` is reachable from all three buildings. From the
three BFS searches, its distances are `3`, `3`, and `1`, respectively, giving
the minimum total:

```text
distance((1, 2), (0, 0)) = 3
distance((1, 2), (0, 4)) = 3
distance((1, 2), (2, 2)) = 1
total = 3 + 3 + 1 = 7
```

The summing matrix for empty cells is:

```text
  0 1 2 3 4
0 - 9 - 9 -
1 9 8 7 8 9
2 10 9 - 9 10
```

Here `-` denotes a building or wall. Every row-1 candidate is reachable from
all three buildings, and `(1, 2)` has the smallest shared sum, `7`.

## 1. Understand

- **Unknown:** The best reachable empty cell and its total distance.
- **Given / data:** Building positions and traversable or blocked cells.
- **Condition / constraints:** Distances are grid path lengths, not direct Euclidean distances.
- **In my own words:** Find one feasible meeting cell minimizing the sum of graph distances.
- **Small example worked by hand:** In the first `3 x 3` grid above, `(1, 0)` has total shortest-path distance `1 + 3 = 4`.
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
