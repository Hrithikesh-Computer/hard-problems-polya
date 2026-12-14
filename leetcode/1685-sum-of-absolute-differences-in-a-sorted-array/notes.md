# Sum of Absolute Differences in a Sorted Array

- Platform / link: [LeetCode 1685](https://leetcode.com/problems/sum-of-absolute-differences-in-a-sorted-array/)
- Difficulty (site rating): Medium

## Introduction

For every value in a sorted array, compute its total absolute distance to all other values.

## Use-Case Story

A data analyst has a sorted set of measurements and wants to know how far each
measurement is, in total, from all the others. The output contains one distance
sum for each input position.

## Problem Statement

- **Inputs / data:** A nondecreasing integer array `nums`.
- **Required result / objective:** Return `answer[i] = sum(|nums[i] - nums[j]|)` for every index `i`.
- **Constraints / evaluation criteria:** The input is sorted, and a direct pairwise calculation is too slow for large arrays.

## Visualized

For `[2, 3, 5]`, the sums are:
`answer[0] = |2-2| + |2-3| + |2-5| = 4`,
`answer[1] = |3-2| + |3-3| + |3-5| = 3`, and
`answer[2] = |5-2| + |5-3| + |5-5| = 5`.
Thus the output is `[4, 3, 5]`.

## 1. Understand

- **Unknown:** The sum of distances from each array element to all elements.
- **Given / data:** Sorted values, which divide naturally into values left and right of each index.
- **Condition / constraints:** Equal values at different indices are counted separately.
- **In my own words:** Evaluate the 1D absolute-distance objective at every candidate location.
- **Edge cases:** One element, duplicates, negative values, all values equal.

## 2. Plan

- **Brute force:** For every index, sum distances to all other indices in `O(n^2)`.
- **Key insight:** Prefix sums give the total contribution from the left and right in constant time per index.

## 3. Carry Out

- Build prefix sums of `nums`.
- For index `i`, compute the left contribution as `nums[i] * i - prefix[i]`.
- Compute the right contribution from the suffix sum and add it to the left contribution.
- This calculates every candidate's L1 cost in `O(n)` time.

## Related Problems

- [LeetCode 462: Minimum Moves to Equal Array Elements II](../0462-minimum-moves-to-equal-array-elements-ii/notes.md) — chooses the candidate minimizing one total absolute-distance cost.
- [LeetCode 1769: Minimum Number of Operations to Move All Balls to Each Box](../1769-minimum-number-of-operations-to-move-all-balls-to-each-box/notes.md) — computes distance sums for every destination using prefix counts.
- [LeetCode 2448: Minimum Cost to Make Array Equal](../2448-minimum-cost-to-make-array-equal/notes.md) — adds weights to the absolute-distance terms.
- [LeetCode 1478: Allocate Mailboxes](../1478-allocate-mailboxes/notes.md) — uses interval distance costs to place multiple centres.
