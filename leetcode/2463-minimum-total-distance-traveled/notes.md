# Minimum Total Distance Traveled

- Platform / link: [LeetCode 2463](https://leetcode.com/problems/minimum-total-distance-traveled/)
- Difficulty (site rating): Hard

## Introduction

Assign robots on a line to factories with limited capacities while minimizing total travel distance.

## Use-Case Story

A warehouse has robots and factories positioned along one straight aisle.
Every robot must be assigned to a factory, and each factory can handle only a
limited number of robots. The assignment should minimize total travel along
the aisle.

## Problem Statement

- **Inputs / data:** Robot positions and factory positions with capacities.
- **Required result / objective:** Assign every robot to a factory and minimize the sum of absolute travel distances.
- **Constraints / evaluation criteria:** Each factory serves at most its capacity; total capacity is sufficient for all robots.

## Visualized

Let robots be at `[0,4]` and factories be `[[1,1],[5,1]]`, where each pair is
`[position, capacity]`. Assign robot `0` to factory `1` and robot `4` to
factory `5`; each travels distance `1`, for total distance `2`, within both
capacities.

## 1. Understand

- **Unknown:** The minimum total assignment distance.
- **Given / data:** Positions on a line, plus the number of robots each factory can repair.
- **Condition / constraints:** A robot is assigned to exactly one factory, and capacities cannot be exceeded.
- **In my own words:** Minimize 1D absolute distance with a capacity-constrained assignment.
- **Edge cases:** One factory, one robot, excess factory capacity, clustered positions.

## 2. Plan

- **Brute force:** Enumerate assignments of robots to factories while respecting capacities.
- **Key insight:** Sort positions; an optimal assignment can match consecutive robots to each factory, enabling dynamic programming over sorted robots and factories.

## 3. Carry Out

- Sort robot positions and factory positions.
- Process factories in order and choose how many next robots each factory repairs, up to its capacity.
- Use dynamic programming or memoized recursion to minimize accumulated absolute distance.

## Related Problems

- [LeetCode 1478: Allocate Mailboxes](../1478-allocate-mailboxes/notes.md) — multiple 1D facilities with unlimited or fixed group assignment costs.
- [LeetCode 1769: Minimum Number of Operations to Move All Balls to Each Box](../1769-minimum-number-of-operations-to-move-all-balls-to-each-box/notes.md) — computes distance to every candidate destination.
- [LeetCode 462: Minimum Moves to Equal Array Elements II](../0462-minimum-moves-to-equal-array-elements-ii/notes.md) — one shared target under absolute distance.
- [LeetCode 2448: Minimum Cost to Make Array Equal](../2448-minimum-cost-to-make-array-equal/notes.md) — weighted movement cost to one shared target.
