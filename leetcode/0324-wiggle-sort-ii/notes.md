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

## Visualized

For the small input `[1, 2, 3]`, sort the values, or select the median `2`.
Place values on opposite sides of the median:

```text
lower: [1]
median: [2]
upper: [3]

1 < 3 > 2
```

One valid rearrangement is `[1, 3, 2]`. The even-index positions hold the lower
values and the odd-index positions hold the higher values.

The median also prevents a degenerate pair of groups. For `[1, 1, 2, 2]`,
splitting the values as evenly as possible gives:

```text
1 < 2 > 1 < 2
```

so `[1, 2, 1, 2]` is one valid result. Equal values on the wrong side can violate
the strict inequalities, so Wiggle Sort II partitions around the median rather
than merely sorting and alternating from the ends.

For a larger example, consider:

```text
[1, 5, 1, 1, 6, 4, 2, 1]
```

Sorting gives `[1, 1, 1, 1, 2, 4, 5, 6]`. The lower values are `1, 1, 1, 1`
and the upper values are `2, 4, 5, 6`; partition around `2`:

```text
even positions: 0 2 4 6
odd positions:  1 3 5 7

0: 1  1: 2  2: 1  3: 4  4: 1  5: 5  6: 1  7: 6
```

The arrangement `[1, 2, 1, 4, 1, 5, 1, 6]` satisfies every strict inequality:

```text
1 < 2 > 1 < 4 > 1 < 5 > 1 < 6
```

Every even position is a low `1`, while every odd position is a strictly higher
value. Multiple valid
arrangements are possible; for example, changing the positions of equal values
does not affect a successful result while all inequalities remain strict.

## 1. Understand

- **Unknown:** An in-place permutation satisfying the strict wiggle inequalities.
- **Given / data:** An unordered array that may contain duplicates.
- **Condition / constraints:** The inequalities are strict, so equal values must be distributed carefully.
- **In my own words:** Find the middle value, then partition values into lower and upper groups in an interleaved order.
- **Small example worked by hand:** `[1, 2, 3]` becomes `[1, 3, 2]`, satisfying `1 < 3 > 2`.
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
