# Sliding Window Median

- Platform / link: [LeetCode 480](https://leetcode.com/problems/sliding-window-median/)
- Difficulty (site rating): Hard

## Introduction

Report the median of every fixed-size window as it slides across an array.

## Use-Case Story

A monitoring dashboard examines recent measurements using a fixed-size
window. As new measurements arrive and old ones leave the window, it reports
the median of the current window.

## Problem Statement

- **Inputs / data:** An integer array `nums` and a window size `k`.
- **Required result / objective:** Return the median for each contiguous window of length `k`.
- **Constraints / evaluation criteria:** Each step inserts one value and removes another; duplicate values must be handled correctly.

## Visualized

For `nums = [1, 3, -1, -3, 5, 3, 6, 7]` and window size `3`, the windows are
`[1,3,-1]`, `[3,-1,-3]`, `[-1,-3,5]`, `[-3,5,3]`, `[5,3,6]`, and `[3,6,7]`.
Their medians are `[1, -1, -1, 3, 5, 6]`, respectively.

## 1. Understand

- **Unknown:** The sequence of window medians.
- **Given / data:** A fixed-size subset that changes by one outgoing and one incoming value per step.
- **Condition / constraints:** The window can have odd or even size; even windows use the average of the two middle values.
- **In my own words:** Maintain a dynamic order statistic under both insertions and deletions.
- **Edge cases:** `k = 1`, `k = len(nums)`, duplicates, negative values.

## 2. Plan

- **Brute force:** Sort each window independently.
- **Key insight:** Maintain two balanced halves and support lazy deletion or another structure that handles removals.

## 3. Carry Out

- Keep a lower max-heap and upper min-heap.
- Track values that have left the window and discard them lazily when they reach a heap top.
- Rebalance the heaps and read the median after each slide.

## Related Problems

- [LeetCode 295: Find Median from Data Stream](../0295-find-median-from-data-stream/notes.md) — maintains the median under insertions only.
- [LeetCode 4: Median of Two Sorted Arrays](../0004-median-of-two-sorted-arrays/notes.md) — static partition-based median finding.
- [LeetCode 462: Minimum Moves to Equal Array Elements II](../0462-minimum-moves-to-equal-array-elements-ii/notes.md) — connects a 1D median to minimizing absolute distance.
