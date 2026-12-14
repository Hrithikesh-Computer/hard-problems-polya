# Minimum Operations to Make a Uni-Value Grid

- Platform / link: [LeetCode 2033](https://leetcode.com/problems/minimum-operations-to-make-a-uni-value-grid/)
- Difficulty (site rating): Medium

## Introduction

Make every grid value equal using fixed-size increments or decrements, minimizing the number of operations.

## Use-Case Story

A calibration grid contains integer readings that can each move only in
fixed-size increments. The operator wants all readings to match with as few
single-cell adjustments as possible, or needs to know if matching is
impossible.

## Problem Statement

- **Inputs / data:** An integer grid and a positive step size `x`.
- **Required result / objective:** Minimum operations to make all values equal, or `-1` if impossible.
- **Constraints / evaluation criteria:** One operation adds or subtracts exactly `x` from one cell.

## Visualized

For grid `[[2,4],[6,8]]` and step `x = 2`, every value has the same remainder
modulo `2`, so a common target is possible. Choosing target `4` takes
`1 + 0 + 1 + 2 = 4` operations. The two middle values are `4` and `6`, and
either target gives the same minimum total of `4`.

## 1. Understand

- **Unknown:** The minimum number of operations or impossibility.
- **Given / data:** Grid values that can each move only in increments of `x`.
- **Condition / constraints:** All values must have the same remainder modulo `x` to reach a common target.
- **In my own words:** Check reachability first, then minimize total operations to a valid common value.
- **Edge cases:** One cell, all values equal, incompatible remainders, duplicate values.

## 2. Plan

- **Brute force:** Try every reachable common target and count the required steps.
- **Key insight:** If all values share a remainder modulo `x`, divide their differences by `x`; a median of the transformed values minimizes the total operations.

## 3. Carry Out

- Flatten the grid and check that all values have the same remainder modulo `x`.
- If not, return `-1`.
- Transform values relative to a shared remainder, choose a median, and sum absolute differences in step units.

## Related Problems

- [LeetCode 462: Minimum Moves to Equal Array Elements II](../0462-minimum-moves-to-equal-array-elements-ii/notes.md) — the unconstrained 1D median-minimizes-L1 case.
- [LeetCode 296: Best Meeting Point](../0296-best-meeting-point/notes.md) — applies independent medians to two spatial coordinates.
- [LeetCode 2448: Minimum Cost to Make Array Equal](../2448-minimum-cost-to-make-array-equal/notes.md) — a weighted version of choosing a common target.
