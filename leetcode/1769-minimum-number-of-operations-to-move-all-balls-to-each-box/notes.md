# Minimum Number of Operations to Move All Balls to Each Box

- Platform / link: [LeetCode 1769](https://leetcode.com/problems/minimum-number-of-operations-to-move-all-balls-to-each-box/)
- Difficulty (site rating): Medium

## Introduction

For every box in a row, calculate the number of adjacent moves needed to bring all balls to it.

## Use-Case Story

A warehouse has a row of boxes, some containing a ball. For each box in turn,
it wants to know the total number of one-box moves needed to bring every ball
there.

## Problem Statement

- **Inputs / data:** A binary string `boxes`, where `boxes[i] == '1'` indicates a ball.
- **Required result / objective:** Return the total movement cost for every possible destination box.
- **Constraints / evaluation criteria:** Moving one ball by one box costs one operation; compute all destinations efficiently.

## Visualized

For `boxes = "110"`, there is one ball in box `0` and one in box `1`.
Moving both to box `0` costs `0 + 1 = 1`; to box `1` costs `1 + 0 = 1`;
to box `2` costs `2 + 1 = 3`. The result is `[1, 1, 3]`.

## 1. Understand

- **Unknown:** The sum of distances from all ball positions to each box index.
- **Given / data:** A 1D line of boxes and their ball counts.
- **Condition / constraints:** Balls move independently and each adjacent step costs one.
- **In my own words:** Evaluate the 1D absolute-distance objective at every index, with repeated positions represented by ball counts.
- **Edge cases:** No balls, one ball, all boxes contain balls, destinations at either end.

## 2. Plan

- **Brute force:** For every destination, sum distances from every ball.
- **Key insight:** A left-to-right pass tracks how many balls and how much movement cost lie on the left; a second pass handles the right.

## 3. Carry Out

- Sweep left to right, adding the number of balls already seen to the running cost at each next box.
- Sweep right to left to add the contribution from balls on the right.
- This obtains all costs in linear time.

## Related Problems

- [LeetCode 1685: Sum of Absolute Differences in a Sorted Array](../1685-sum-of-absolute-differences-in-a-sorted-array/notes.md) — computes distance sums for every candidate from sorted values.
- [LeetCode 462: Minimum Moves to Equal Array Elements II](../0462-minimum-moves-to-equal-array-elements-ii/notes.md) — chooses the candidate minimizing an absolute-distance sum.
- [LeetCode 1478: Allocate Mailboxes](../1478-allocate-mailboxes/notes.md) — extends 1D distance minimization to multiple facilities.
- [LeetCode 2463: Minimum Total Distance Traveled](../2463-minimum-total-distance-traveled/notes.md) — adds capacities and assignment decisions.
