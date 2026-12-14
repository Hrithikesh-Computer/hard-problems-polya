# Minimum Cost to Make Array Equal

- Platform / link: [LeetCode 2448](https://leetcode.com/problems/minimum-cost-to-make-array-equal/)
- Difficulty (site rating): Hard

## Introduction

Choose a common integer target for an array when changing each element has its own cost per unit.

## Use-Case Story

A service must bring several devices to one integer setting. Each device has a
different cost for every unit of adjustment, so the best shared setting
minimizes the total weighted adjustment cost.

## Problem Statement

- **Inputs / data:** Equal-length integer arrays `nums` and positive `cost`.
- **Required result / objective:** Minimize `sum(cost[i] * |nums[i] - target|)` over integer targets.
- **Constraints / evaluation criteria:** Each element has a different positive weight; values can be large, so use a sufficiently wide sum type.

## Visualized

For `nums = [1,3,5]` and `cost = [1,2,1]`, target `3` costs
`1*|1-3| + 2*|3-3| + 1*|5-3| = 2 + 0 + 2 = 4`. The cumulative weight on each
side of `3` is at most half the total weight, so `3` is a weighted median and
minimizes the cost.

## 1. Understand

- **Unknown:** The target value with minimum total weighted adjustment cost.
- **Given / data:** 1D positions and a weight for each position.
- **Condition / constraints:** Moving position `i` by one unit costs `cost[i]`.
- **In my own words:** Find the weighted median under weighted absolute distance.
- **Edge cases:** One element, equal positions, one position with most of the total weight, even total weight.

## 2. Plan

- **Brute force:** Evaluate the weighted cost at every target in the range of `nums`.
- **Key insight:** A weighted median minimizes the sum of weighted absolute deviations; sort by position and locate where cumulative weight reaches half the total.

## 3. Carry Out

- Sort `(nums[i], cost[i])` pairs by position.
- Accumulate weights until at least half the total weight is reached.
- Evaluate the objective at a weighted median, using wide integer arithmetic.

## Related Problems

- [LeetCode 462: Minimum Moves to Equal Array Elements II](../0462-minimum-moves-to-equal-array-elements-ii/notes.md) — the equal-weight median case.
- [LeetCode 1685: Sum of Absolute Differences in a Sorted Array](../1685-sum-of-absolute-differences-in-a-sorted-array/notes.md) — efficiently evaluates unweighted distance sums.
- [LeetCode 1478: Allocate Mailboxes](../1478-allocate-mailboxes/notes.md) — uses median costs for groups of houses.
- [LeetCode 1515: Best Position for a Service Centre](../1515-best-position-for-a-service-centre/notes.md) — continuous 2D Euclidean distance rather than weighted 1D absolute distance.
