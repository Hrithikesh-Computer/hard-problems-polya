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
- **Constraints / evaluation criteria:** Both arrays are sorted and at least one is non-empty; target `O(log(m+n))` time.

## 1. Understand

### What do we know?

- The unknown is the median of the combined sorted values.
- The inputs are `nums1` and `nums2`, both sorted.
- The target time is `O(log(m + n))`.
- Either input may be empty; duplicates and large differences are also possible.

In plain language: **Find the middle position(s) of the merged order without
actually merging the arrays.**

### 1. One sorted array + one number

Fix `A = [1, 3, 5, 7, 9]`. Each row inserts one number `x` into the merged
order.

| `x` | Merged result | Median |
|---:|---|---:|
| 0 | `[0, 1, 3, 5, 7, 9]` | 4 |
| 1 | `[1, 1, 3, 5, 7, 9]` | 4 |
| 2 | `[1, 2, 3, 5, 7, 9]` | 4 |
| 3 | `[1, 3, 3, 5, 7, 9]` | 4 |
| 4 | `[1, 3, 4, 5, 7, 9]` | 4.5 |
| 5 | `[1, 3, 5, 5, 7, 9]` | 5 |
| 6 | `[1, 3, 5, 6, 7, 9]` | 5.5 |
| 7 | `[1, 3, 5, 7, 7, 9]` | 6 |
| 8 | `[1, 3, 5, 7, 8, 9]` | 6 |
| 9 | `[1, 3, 5, 7, 9, 9]` | 8 |
| 10 | `[1, 3, 5, 7, 9, 10]` | 8 |

**Observed pattern**

- The median comes from the middle pair for a combined size of `6`.
- For `x = 0` through `3`, the middle pair is `3` and `5`, so the median is
  `4`. For `x = 9` or `10`, the middle pair is `7` and `9`, so it is `8`.
- The median stays constant across ranges of `x`; it jumps only when `x`
  changes which of the middle positions it occupies.

### 2. One sorted array + an array of size 2, 3, 4, ...

Keep `A = [1, 3, 5, 7, 9]` fixed and grow the second sorted array.

| Second array | Combined result | Combined size | Median |
|---|---|---:|---:|
| `[2, 8]` | `[1, 2, 3, 5, 7, 8, 9]` | 7 | 5 |
| `[2, 6, 8]` | `[1, 2, 3, 5, 6, 7, 8, 9]` | 8 | 5.5 |
| `[0, 2, 6, 10]` | `[0, 1, 2, 3, 5, 6, 7, 9, 10]` | 9 | 5 |
| `[0, 2, 4, 6, 8]` | `[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]` | 10 | 4.5 |

**What changes as the arrays grow?**

| Combined size | How to calculate the median |
|---|---|
| Odd | Take the single value in the exact middle |
| Even | Average the two values in the middle |

### 3. Turn the examples into a rule

Instead of merging and counting, split the shorter array with a cut:

1. Choose `i`, a possible cut in the shorter array.
2. Compute `j = (m + n + 1) // 2 - i`, the complementary cut.
3. Check that every left-side value is at most every right-side value.
4. Move `i` left or right until both cross-boundary conditions hold.

The left partition size is fixed by the combined length:

| Combined size | Left partition size | Odd or even result |
|---:|---:|---|
| `2k + 1` | `k + 1` | `max(left1, left2)` |
| `2k` | `k` | `(max(left1, left2) + min(right1, right2)) / 2` |

### 4. Small cases as a checklist

| Case | Shorter array | Longer array | Combined size | Valid cut | Median |
|---|---|---|---:|---|---:|
| One number | `[]` | `[8]` | 1 | `i = 0, j = 1` | 8 |
| Two length-1 arrays | `[1]` | `[1]` | 2 | `i = 0 or 1` | 1 |
| One size-2 array | `[2]` | `[1, 3]` | 3 | `i = 1, j = 1` | 2 |
| Two size-2 arrays | `[1, 2]` | `[3, 4]` | 4 | `i = 1, j = 1` | 2.5 |
| Sizes 2 and 5 | `[2, 8]` | `[1, 3, 5, 7, 9]` | 7 | `i = 1, j = 3` | 5 |

### 5. Binary-search walkthrough

For `[2, 8]` and `[1, 3, 5, 7, 9]`:

- The combined size is `7`, so the left partition has `4` values.
- Search the shorter array.
- Try `i = 1`; then `j = (7 + 1) // 2 - 1 = 3`.

```text
nums1:  [2 | 8]
nums2:  [1, 3, 5 | 7, 9]

left1 = 2, right1 = 8
left2 = 5, right2 = 7
```

The cut is valid because:

- `left1 <= right2`: `2 <= 7`
- `left2 <= right1`: `5 <= 8`

The merged left half is `[1, 2, 3, 5]`, so the median is `max(2, 5) = 5`.

**If the cut is wrong**

Try `i = 0` for the same arrays:

```text
nums1:  [] | [2, 8]
nums2:  [1, 3, 5, 7 | 9]
```

- `left1 = -inf`, `right1 = 2`
- `left2 = 7`, `right2 = 9`

The condition `left2 <= right1` fails because `7 > 2`. Too few values came
from `nums1`, so move `left = i + 1`.

### 6. Boundary cases

| `nums1` | `nums2` | Why it matters |
|---|---|---|
| `[]` | `[-10, 0, 10]` | One array is empty |
| `[1, 2]` | `[3, 4]` | Entire shorter array is left |
| `[3, 4]` | `[1, 2]` | Entire shorter array is right |
| `[1, 1]` | `[1, 1]` | Duplicate values |
| `[10**35]` | `[-10**35]` | Very large opposite values |
| `[10**300]` | `[10**300]` | Very large equal values |

## 2. Plan

- **Seen this or part of it before?** The median of a merged sequence is just the element(s) at the middle index.
- **Related problem I already solved:** Merge two sorted arrays; linear merge then choose the middle.
- **Simpler version I can solve first:** Merge the arrays in linear time and find the middle.
- **Brute force + complexity:** Merge both arrays, then select the middle: `O(m+n)` time and `O(m+n)` extra space.
- **Ideas tried that FAILED (and why):** Trying to find `x` from only one side, or comparing only the array beginnings, is not enough: duplicates and an empty side can move the median differently.
- **Key insight:** Do not search for the median value directly. Search for the cut that leaves exactly the left half of the combined length on one side of the cut.

## 3. Carry Out

- **Algorithm steps:**
  1. Swap the inputs if needed so `nums1` is the shorter array.
  2. Binary-search a cut `i` from `0` to `len(nums1)`; calculate
     `j = (m + n + 1) // 2 - i`.
  3. Read the values next to each cut. Use negative/positive infinity when a
     cut is at an array boundary.
  4. If `left1 <= right2` and `left2 <= right1`, return the middle value for
     odd length or the average of the two middle values for even length.
  5. If `left1 > right2`, move the cut in `nums1` left. Otherwise, move it
     right.
- **Why it is correct (invariant / proof sketch):** The complementary cuts
  always leave exactly half (rounded up) of the combined values on the left.
  Since both arrays are sorted, the partition is correctly ordered exactly
  when `left1 <= right2` and `left2 <= right1`. If `left1 > right2`, the cut
  in `nums1` is too far right; otherwise a failed partition means the cut is
  too far left. Binary search therefore finds a valid cut. The greatest value
  on the left is the median for odd length; for even length, average it with
  the least value on the right.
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
