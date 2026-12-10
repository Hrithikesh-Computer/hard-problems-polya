# Median of Two Sorted Arrays

- Platform / link: LeetCode / https://leetcode.com/problems/median-of-two-sorted-arrays/
- Difficulty (site rating): Hard
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Find the middle value(s) of the merged order without fully merging the arrays.

## Use-Case Story

An analytics service receives two already-sorted streams of measurements and needs their combined median for a dashboard. The streams are too large to merge just to find the middle value.

## Problem Statement

- **Inputs / data:** Two individually sorted arrays, `nums1` and `nums2`.
- **Required result / objective:** The median of the combined sorted values.
- **Constraints / evaluation criteria:** Target `O(log(m+n))` time; check the current statement for empty-array and size limits.

## 1. Understand

- **Unknown:** The median of the combined sorted values.
- **Given / data:** Two individually sorted arrays, `nums1` and `nums2`.
- **Condition / constraints (and what complexity they imply):** Target `O(log(m+n))` time; check the current statement for empty-array and size limits.
- **In my own words:** Find the middle value(s) of the merged order without fully merging the arrays.
- **Small example worked by hand:**
- **Edge cases:** One array empty; both arrays length one; highly unbalanced lengths; duplicates; all values in one array less than the other.

## 2. Plan

- **Seen this or part of it before?**
- **Related problem I already solved:**
- **Simpler version I can solve first:** Merge the arrays in linear time and find the middle.
- **Brute force + complexity:** Merge both arrays, then select the middle: `O(m+n)` time and `O(m+n)` extra space.
- **Ideas tried that FAILED (and why):**
- **Key insight:**

## 3. Carry Out

- **Algorithm steps:**
- **Why it is correct (invariant / proof sketch):**
- **Code:** `solution.py`; brute force: `brute.py`

## 4. Look Back

- **Stress test passed?** Yes: 1,000 seeded differential cases against the linear merge reference, plus empty-side, duplicate, and large-magnitude cases.
- **Time / space complexity:** `O(log(min(m,n)))` time and `O(1)` auxiliary space.
- **Boundary sentinels:** Use infinities for missing partition values rather than fixed-magnitude integers, so valid inputs are not mistaken for sentinels.
- **Why it is correct:** A valid partition puts the left half of the combined sorted order on the left of both cut points. Binary search moves the cut in the shorter array until the two cross-boundary inequalities hold; the median is the greatest left value, or the average of that and the least right value.
- **Alternative solutions:**
- **Key insight in ONE sentence:**
- **What blocked me:**
- **Where else can this idea be used?** (link `patterns/`)
- **Re-solve dates:** +1 week / +1 month / +3 months
