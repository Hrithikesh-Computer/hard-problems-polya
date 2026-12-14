# Kth Largest Element in an Array

- Platform / link: [LeetCode 215](https://leetcode.com/problems/kth-largest-element-in-an-array/)
- Difficulty (site rating): Medium

## Introduction

Find one requested rank in an unsorted array without necessarily sorting every value.

## Use-Case Story

A leaderboard receives a batch of scores and needs to report the score at rank
`k` from the top. It only needs that ranked score, not a fully sorted copy of
every score.

## Problem Statement

- **Inputs / data:** An integer array `nums` and a valid rank `k`.
- **Required result / objective:** Return the `k`th largest value.
- **Constraints / evaluation criteria:** The array is unsorted; `k` is between 1 and the array length.

## Visualized

For `nums = [3, 2, 1, 5, 6, 4]` and `k = 2`, sorting in descending order gives
`[6, 5, 4, 3, 2, 1]`; the second entry is `5`. A selection algorithm can find
that partition value without fully sorting the array.

## 1. Understand

- **Unknown:** The value at rank `k` in descending order.
- **Given / data:** Unordered integer values.
- **Condition / constraints:** Duplicates count as separate positions in the ordering.
- **In my own words:** Find an order statistic; the median is the middle order statistic or pair.
- **Edge cases:** `k = 1`, `k = n`, duplicates, and a single value.

## 2. Plan

- **Brute force:** Sort and index the requested rank.
- **Key insight:** A heap or quickselect can find a rank without fully sorting the array.

### Build the idea

Take `nums = [3, 2, 1, 5, 6, 4]`. Scan the array to find the largest value, remove it from consideration, then scan the remaining values for the next largest:

1. Largest is `6`; remaining values: `[3, 2, 1, 5, 4]`.
2. Next largest is `5`; remaining values: `[3, 2, 1, 4]`.
3. Next largest is `4`; remaining values: `[3, 2, 1]`.
4. Next largest is `3`; remaining values: `[2, 1]`.
5. Next largest is `2`; remaining value: `[1]`.
6. Next largest is `1`.

This gives the descending order `6, 5, 4, 3, 2, 1`. For `k = 2`, stop after the second pass and return `5`; there is no need to find the remaining values. This repeated-scan method explains the ranks, though a heap or quickselect can avoid rescanning the whole remaining array each time.

### Min-heap of size `k`

Keep a **min-heap of size at most `k`**. Its root is the smallest value currently kept:

1. Insert each value until the heap contains `k` values.
2. For each later value, compare it with the root. If it is larger, replace the root; otherwise ignore it.
3. After processing the array, the heap contains the `k` largest values seen, and its root is the `k`th largest.

For `nums = [3, 2, 1, 5, 6, 4]` and `k = 2`:

| Value | Action | Heap (root first) |
|---|---|---|
| `3` | Insert | `[3]` |
| `2` | Insert | `[2, 3]` |
| `1` | Ignore; it is not larger than the root `2` | `[2, 3]` |
| `5` | Replace root `2` | `[3, 5]` |
| `6` | Replace root `3` | `[5, 6]` |
| `4` | Ignore; it is not larger than the root `5` | `[5, 6]` |

The root is `5`, so the second-largest value is `5`. The heap keeps only `k` values, giving `O(n log k)` time and `O(k)` extra space.

### Max-heap and remove the maximum `k` times

Another direct approach is to heapify all values into a max-heap, where the root is the largest value. Remove the root `k - 1` times; the root left afterward is the `k`th largest. For the example above with `k = 2`, remove `6` first, then the new root is `5`, which is the answer.

Building the heap takes `O(n)` time, and removing the maximum `k - 1` times takes `O(k log n)`, for `O(n + k log n)` total time and `O(n)` extra space. This is straightforward, but the size-`k` min-heap uses less space when `k` is small.

### Quickselect using the quicksort partition

Quicksort partitions the array around a pivot, then sorts both sides. For this problem, use the same partition step but continue only on the side containing the target rank. This is called **quickselect**.

For ascending partition order, convert the `k`th-largest rank to a zero-based index: `target = nums.length - k`. With `nums = [3, 2, 1, 5, 6, 4]` and `k = 2`, the target index is `6 - 2 = 4`:

1. Choose the last value, `4`, as pivot and partition. The array becomes `[3, 2, 1, 4, 6, 5]`; the pivot is at index `3`.
2. Index `4` is to the right of the pivot, so partition only that side, `[6, 5]`, using `5` as pivot. It becomes `[5, 6]`, with pivot at index `4`.
3. The pivot is at the target index, so return `5`.

Unlike quicksort, quickselect does not sort the parts it does not need. With randomized pivots, it takes expected `O(n)` time; its worst case is `O(n^2)`. An iterative in-place implementation uses `O(1)` extra space.

### Sort the whole array

For the simplest approach, sort `nums` in ascending order and return the value at index `n - k`. For the example, sorting gives `[1, 2, 3, 4, 5, 6]`; with `k = 2`, index `6 - 2 = 4` contains `5`. This takes `O(n log n)` time and is a good choice when the sorted array is useful afterward.

### Count frequencies when the value range is small

If values are integers in a reasonably small range, count how often each value appears. Scan from the largest value downward with a remaining rank initialized to `k`: if the current value's count is at least the remaining rank, that value is the answer; otherwise subtract its count from the remaining rank and continue. For the example, `6` accounts for rank 1; after skipping it, `5` is rank 1 of the remaining values, so the answer for `k = 2` is `5`.

If the range has width `R = max(nums) - min(nums) + 1`, this takes `O(n + R)` time and `O(R)` space. It is unsuitable when values can span a very large range.

### Deterministic selection (median of medians)

Quickselect's partition strategy can also use a carefully chosen pivot to guarantee linear worst-case time. Divide the values into groups of five, find each group's median, then recursively find the median of those medians and use it as the pivot. Partition around that pivot and continue only in the part containing index `n - k`.

This **median-of-medians** method takes `O(n)` worst-case time, but has more implementation overhead than randomized quickselect. It is mainly useful when a worst-case guarantee matters.

## 3. Carry Out

- Compare the full-sort baseline with a selection approach.
- Relate the target rank to the middle index when studying medians.

## Related Problems

- [LeetCode 88: Merge Sorted Array](../0088-merge-sorted-array/notes.md) — merge sorted input before selecting a middle value.
- [LeetCode 324: Wiggle Sort II](../0324-wiggle-sort-ii/notes.md) — uses a median and partitioning to arrange an array.
- [LeetCode 4: Median of Two Sorted Arrays](../0004-median-of-two-sorted-arrays/notes.md) — finds the median rank across two sorted arrays.
- [LeetCode 462: Minimum Moves to Equal Array Elements II](../0462-minimum-moves-to-equal-array-elements-ii/notes.md) — the median rank also minimizes 1D absolute distance.
