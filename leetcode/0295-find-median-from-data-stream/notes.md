# Find Median from Data Stream

- Platform / link: [LeetCode 295](https://leetcode.com/problems/find-median-from-data-stream/)
- Difficulty (site rating): Hard

## Introduction

Maintain the median while numbers are inserted one at a time.

## Use-Case Story

A monitoring service receives measurements continuously and periodically
reports their current median. It must update its maintained data as each
measurement arrives rather than sort the entire history for every report.

## Problem Statement

- **Inputs / data:** A stream of integer insertions.
- **Required result / objective:** Support adding a number and querying the current median.
- **Constraints / evaluation criteria:** The values arrive online; queries must not require sorting the full stream each time.

## Visualized

Insert `1`: the stream is `[1]`, so the median is `1`. Insert `2`: the middle
two values are `1` and `2`, so the median is `1.5`. Insert `3`: the middle
value is `2`. The query is based on the values seen so far, not future inputs.

## 1. Understand

- **Unknown:** The middle value, or average of the two middle values, after each insertion.
- **Given / data:** A growing collection with no guarantee of arrival order.
- **Condition / constraints:** Insertions and median queries are interleaved.
- **In my own words:** Maintain the two halves around the median as the data changes.
- **Edge cases:** Empty query behavior per API, duplicates, odd/even counts, negative values.

## 2. Plan

- **Brute force:** Insert into a list, sort before each query, and read the middle.
- **Key insight:** Keep a max-heap for the lower half and a min-heap for the upper half, balancing their sizes.

## 3. Carry Out

- Insert each value into the appropriate half.
- Rebalance so the lower half has either the same number of values as the upper half or one extra.
- Read the median from the heap tops.

## Related Problems

- [LeetCode 4: Median of Two Sorted Arrays](../0004-median-of-two-sorted-arrays/notes.md) — finds the median of two static sorted halves.
- [LeetCode 480: Sliding Window Median](../0480-sliding-window-median/notes.md) — adds removals as the window advances.
- [LeetCode 462: Minimum Moves to Equal Array Elements II](../0462-minimum-moves-to-equal-array-elements-ii/notes.md) — uses the median to minimize 1D absolute distance.
