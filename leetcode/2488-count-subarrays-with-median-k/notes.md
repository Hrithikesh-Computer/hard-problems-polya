# Count Subarrays With Median K

- Platform / link: [LeetCode 2488](https://leetcode.com/problems/count-subarrays-with-median-k/)
- Difficulty (site rating): Hard

## Introduction

Count the contiguous subarrays whose median is a specified value `k`.

## Use-Case Story

A sequence analyst wants to count every contiguous time interval whose middle
value is a particular threshold `k`. Each interval is evaluated on its own,
and only its median determines whether it is counted.

## Problem Statement

- **Inputs / data:** A permutation `nums` of the integers from 1 through `n`, and a value `k` that occurs in `nums`.
- **Required result / objective:** Count subarrays whose median is `k`.
- **Constraints / evaluation criteria:** Values are distinct; the subarray must contain `k` for `k` to be its median.

## Visualized

For permutation `[3,2,1,4,5]` with `k = 4`, the subarrays `[4]` and
`[1,4,5]` have median `4`. Extending left to include `2` gives `[2,1,4,5]`,
whose two middle values are `2` and `4` and whose median is `3`, not `4`.
Thus the count for this input is `2`.

## 1. Understand

- **Unknown:** The number of valid subarrays.
- **Given / data:** A unique pivot value `k` and its position in the array.
- **Condition / constraints:** Values greater than and less than `k` determine whether `k` is in the middle after sorting.
- **In my own words:** Count intervals around `k` whose left/right balance makes `k` the median.
- **Edge cases:** `k` at either end, a one-element interval, even- and odd-length intervals.

## 2. Plan

- **Brute force:** Enumerate subarrays containing `k`, sort each, and check its median.
- **Key insight:** Treat values relative to `k` as greater or less and count the balance conditions with prefix frequencies.

## 3. Carry Out

- Split each candidate interval around the index of `k`.
- Build counts of greater-minus-less balance on each side.
- Match left and right balances that make `k` the median under the problem's definition.

## Related Problems

- [LeetCode 4: Median of Two Sorted Arrays](../0004-median-of-two-sorted-arrays/notes.md) — finds a median as an order statistic.
- [LeetCode 462: Minimum Moves to Equal Array Elements II](../0462-minimum-moves-to-equal-array-elements-ii/notes.md) — uses the median to minimize absolute distance.
- [LeetCode 295: Find Median from Data Stream](../0295-find-median-from-data-stream/notes.md) — maintains the middle order statistic as data arrives.
