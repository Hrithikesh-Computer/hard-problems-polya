# Wiggle Sort II

- Platform / link: [LeetCode 324](https://leetcode.com/problems/wiggle-sort-ii/)
- Difficulty (site rating): Medium

## Introduction

Rearrange an array into an alternating low-high pattern, using its median to separate values.

## Use-Case Story

A visualization needs a sequence whose neighboring values alternate between
lower and higher values, making local rises and dips easy to see. The input
values must be rearranged in place into that pattern.

## Problem Statement

- **Inputs / data:** An integer array `nums`.
- **Required result / objective:** Rearrange in-place so `nums[0] < nums[1] > nums[2] < nums[3]...`.
- **Constraints / evaluation criteria:** The problem guarantees a valid arrangement exists; aim for linear time and constant extra space.

## 1. Understand

- **Unknown:** An in-place permutation satisfying the strict wiggle inequalities.
- **Given / data:** An unordered array that may contain duplicates.
- **Condition / constraints:** The inequalities are strict, so equal values must be distributed carefully.
- **In my own words:** Find the middle value, then partition values into lower and upper groups in an interleaved order.
- **Edge cases:** Many duplicates, all values equal when allowed by the guarantee, odd and even lengths.

## 2. Plan

- **Brute force:** Sort and interleave the lower and upper halves.
- **Key insight:** Select the median and use a three-way partition with virtual indexing to place larger values at odd indices and smaller values at even indices.

## 3. Carry Out

- Find the median with quickselect or another selection algorithm.
- Three-way partition around it using a virtual index mapping.
- Verify the final strict alternating inequalities.

## Related Problems

- [LeetCode 215: Kth Largest Element in an Array](../0215-kth-largest-element-in-an-array/notes.md) — median selection is a special order-statistic selection.
- [LeetCode 4: Median of Two Sorted Arrays](../0004-median-of-two-sorted-arrays/notes.md) — finds the median rank from sorted inputs.
- [LeetCode 2488: Count Subarrays With Median K](../2488-count-subarrays-with-median-k/notes.md) — uses median balance conditions rather than rearranging values.
