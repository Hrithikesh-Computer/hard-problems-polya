# Merge Sorted Array

- Platform / link: [LeetCode 88](https://leetcode.com/problems/merge-sorted-array/)
- Difficulty (site rating): Easy

## Introduction

Merge two sorted arrays into one sorted array, using the spare capacity already present in the destination array.

## Use-Case Story

A reporting tool has two sorted lists of records and a destination buffer large
enough to hold both. It needs one sorted list in that buffer, without allocating
a separate array for the merged result.

## Problem Statement

- **Inputs / data:** Sorted values in the first `m` positions of `nums1`, plus a sorted array `nums2`.
- **Required result / objective:** Put all values into `nums1` in sorted order.
- **Constraints / evaluation criteria:** `nums1` has capacity for `m + n` values; the merge must be done in-place.

## Visualized

Start with `nums1 = [1, 2, 3, 0, 0, 0]`, `m = 3`, and
`nums2 = [2, 5, 6]`. Fill from the back: place `6`, then `5`, then compare
`3` with `2` and place `3`; the remaining `2, 2, 1` fill the front. The final
array is `[1, 2, 2, 3, 5, 6]`, with the initialized prefix preserved.

## 1. Understand

- **Unknown:** The final merged array.
- **Given / data:** Two sorted arrays and the number of initialized values in `nums1`.
- **Condition / constraints:** Preserve all values and sorted order without allocating a merged output array.
- **In my own words:** Merge from the end so unmerged values in `nums1` are not overwritten.
- **Edge cases:** Either input is empty, duplicate values, one array entirely precedes the other.

## 2. Plan

- **Brute force:** Copy the initialized values of `nums1`, then merge into a new array.
- **Key insight:** Fill from right to left, placing the largest remaining value into the last free slot.

### Build the idea

Start with one sorted array and one number to insert. For `[1, 3, 5, _]` and `4`, compare from the end: move `5` into the free slot, then put `4` in its place. The result is `[1, 3, 4, 5]`. This works because the largest value goes into the last free slot, so the initialized values are not overwritten.

Now replace that one number with a larger sorted array. The same comparison-and-place step repeats until the second array is empty. For example, let `nums1` contain five initialized values and eight free slots:

- Start with `nums1 = [1, 4, 8, 12, 15, _, _, _, _, _, _, _, _]` and `nums2 = [2, 3, 5, 6, 7, 9, 10, 11]`.
- Compare the values from the right and fill `nums1` from right to left. The values placed are `15, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2`.
- `nums2` is now exhausted, and the remaining `1` is already in place. The merged `nums1` is `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15]`.

The array sizes do not change the rule: repeatedly place the larger of the two rightmost unmerged values into the last free slot.

## 3. Carry Out

- Compare the last unmerged values and write the larger one at the end of `nums1`.
- Continue until `nums2` is exhausted; any remaining prefix of `nums1` is already in place.

## Alternative Approaches

The backward two-pointer method above is the most efficient way to meet the in-place requirement. These alternatives are useful for comparison:

### Copy `nums1`'s initialized values and merge forward

Copy the first `m` values of `nums1` into a temporary array. Then use pointers into that copy and `nums2`, writing the smaller next value to `nums1` from the front. Copy whichever input has remaining values when the other is exhausted.

This takes `O(m + n)` time and `O(m)` extra space. It is easy to reason about, but needs a copy so writes do not overwrite unread values from `nums1`.

### Insert values from `nums2` one at a time

For each value in `nums2`, find where it belongs in the initialized portion of `nums1`, shift the larger values one position right, and insert it. This uses `O(1)` extra space but can take `O(n(m + n))` time because many values may need to be shifted repeatedly.

### Append and sort

Copy `nums2` into the spare slots at the end of `nums1`, then sort all `m + n` values. This takes `O((m + n) log(m + n))` time. It is simple but ignores that both inputs are already sorted; the sort's extra-space use depends on the sorting algorithm.

### Gap method

Copy `nums2` into the spare slots, then treat `nums1` as one array of length `m + n`. Compare and swap values separated by a gap, starting with about half the array length and repeatedly shrinking the gap until it reaches 1. This Shell-sort-style method uses `O(1)` extra space and `O((m + n) log(m + n))` time, but is more complicated and slower than the backward two-pointer method.

## Related Problems

- [LeetCode 4: Median of Two Sorted Arrays](../0004-median-of-two-sorted-arrays/notes.md) — a merge-based solution is the baseline for finding the median.
- [LeetCode 215: Kth Largest Element in an Array](../0215-kth-largest-element-in-an-array/notes.md) — moves from merging sorted input to selecting an order statistic.
