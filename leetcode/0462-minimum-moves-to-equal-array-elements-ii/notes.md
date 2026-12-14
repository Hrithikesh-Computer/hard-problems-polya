# Minimum Moves to Equal Array Elements II

- Platform / link: [LeetCode 462](https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/)
- Difficulty (site rating): Medium

## Introduction

Choose a common integer value for an array while minimizing the number of
single-step increments and decrements.

## Use-Case Story

A calibration process has several integer readings and can adjust each reading
one unit at a time. It needs a shared target requiring the fewest total
adjustments across all readings.

## Problem Statement

- **Inputs / data:** An unordered integer array `nums`.
- **Required result / objective:** Minimum moves to make every element equal; one move increments or decrements one element by 1.
- **Constraints / evaluation criteria:** Values can be negative and may repeat; the chosen target is an integer.

## Examples

### Example 1

```text
Input:  nums = [1, 2, 3]
Output: 2
```

Sorting gives `[1, 2, 3]`. Choose `2`, the median:

```text
|1 - 2| + |2 - 2| + |3 - 2| = 1 + 0 + 1 = 2
```

No other target has a smaller total, so the minimum is `2`.

### Example 2

```text
Input:  nums = [1, 10, 2, 9]
Output: 16
```

Sorting gives `[1, 2, 9, 10]`. With an even number of elements, both `2` and
`9` are medians and either produces the minimum cost:

```text
|1 - 2| + |2 - 2| + |9 - 2| + |10 - 2| = 16
|1 - 9| + |2 - 9| + |9 - 9| + |10 - 9| = 16
```

Every integer target between `2` and `9`, inclusive, has the same minimum cost
of `16`.

### Example 3

```text
Input:  nums = [4, 4, 4, 4]
Output: 0
```

All values are already equal, so no increments or decrements are needed.

## Visualized

For `[1, 2, 9]`, choose the median target `2`. The elements require
`|1-2| = 1`, `|2-2| = 0`, and `|9-2| = 7` unit moves, for a total of `8`.
Choosing a different target cannot reduce the sum of absolute deviations.

## 1. Understand

- **Unknown:** The minimum number of moves.
- **Given / data:** Integer positions on a number line.
- **Condition / constraints:** Every move changes one value by exactly 1.
- **In my own words:** Choose one 1D meeting point minimizing the sum of absolute distances.
- **Edge cases:** One value, duplicates, even-sized input, negative values.

## 2. Plan

- **Brute force:** Try every target between the minimum and maximum values.
- **Key insight:** A median minimizes `sum(|nums[i] - target|)`.

## 3. Carry Out

- Sort the values and choose a median; sum the absolute differences from it.
- The cost decreases as the target moves toward the median and increases after passing it.

## Related Problems

- [LeetCode 4: Median of Two Sorted Arrays](../0004-median-of-two-sorted-arrays/notes.md) — finds a median as an order statistic.
- [LeetCode 1685: Sum of Absolute Differences in a Sorted Array](../1685-sum-of-absolute-differences-in-a-sorted-array/notes.md) — computes absolute-distance costs for every array position with prefix sums.
- [LeetCode 2033: Minimum Operations to Make a Uni-Value Grid](../2033-minimum-operations-to-make-a-uni-value-grid/notes.md) — adds a step-size congruence constraint to choosing a median.
- [LeetCode 2448: Minimum Cost to Make Array Equal](../2448-minimum-cost-to-make-array-equal/notes.md) — generalizes the ordinary median to a weighted median.
- [LeetCode 2488: Count Subarrays With Median K](../2488-count-subarrays-with-median-k/notes.md) — uses balance counting to reason about medians of subarrays.
- [LeetCode 296: Best Meeting Point](../0296-best-meeting-point/notes.md) — applies the absolute-distance median independently to two coordinates.
- [LeetCode 1478: Allocate Mailboxes](../1478-allocate-mailboxes/notes.md) — extends one 1D centre to `k` centres.
- [LeetCode 1515: Best Position for a Service Centre](../1515-best-position-for-a-service-centre/notes.md) — changes the distance metric to 2D Euclidean distance.
