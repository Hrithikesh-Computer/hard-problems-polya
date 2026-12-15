# Median of Two Sorted Arrays

- Platform / link: LeetCode / https://leetcode.com/problems/median-of-two-sorted-arrays/
- Difficulty (site rating): Hard
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Find the middle value or values of two sorted arrays without fully merging them.
This gives the median of all the values while avoiding the work of constructing
the complete merged array.

## Use-Case Story

An analytics service receives two already-sorted batches of measurements and
needs their combined median for a report. It can use the order in each batch to
find the middle measurement without storing a third, merged copy of all values.

## Problem Statement

- **Inputs / data:** Two sorted arrays `nums1` and `nums2`; at least one is non-empty.
- **Required result / objective:** Return the median of all values in both arrays.
- **Constraints / evaluation criteria:** The target time is `O(log(m + n))`; either input may be empty.

## Visualized

For `nums1 = [1, 3]` and `nums2 = [2]`, the merged order would be
`[1, 2, 3]`, whose middle value is `2`. A binary-partition solution can put
`1` on the left from the first array and `2` on the left from the second;
the largest left value is `2` and the smallest right value is `3`. Since the
combined length is odd, the median is the largest left value, `2`.

## 1. Understand

### What do we know?

- The unknown is the median of the combined sorted values.
- The inputs are `nums1` and `nums2`, both sorted.
- The target time is `O(log(m + n))`.
- Either input may be empty; duplicates and large differences are also possible.

In plain language: **Find the middle position(s) of the merged order without
actually merging the arrays.**

### Exploration 1: one sorted array + one number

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
- For `x = 7` or `8`, the middle pair is `5` and `7`, so the median is `6`.
- The median stays constant across ranges of `x`; it jumps only when `x`
  changes which of the middle positions it occupies.

### Exploration 2: one sorted array + a second array of size 2, 3, 4, ...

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

**How the individual array sizes affect the total**

The parity of each input length combines to determine the parity of the total.
It is the **combined** length—not either array's length by itself—that decides
whether the median is one value or the average of two.

| `len(nums1)` | `len(nums2)` | Example arrays | Combined size | Median |
|---|---|---|---|---:|
| Odd (3) | Odd (3) | `[1, 5, 9]`, `[2, 6, 10]` | Even (6) | 5.5 |
| Odd (3) | Even (2) | `[1, 5, 9]`, `[2, 6]` | Odd (5) | 5 |
| Even (2) | Odd (3) | `[1, 5]`, `[2, 6, 9]` | Odd (5) | 5 |
| Even (2) | Even (2) | `[1, 5]`, `[2, 6]` | Even (4) | 3.5 |

So two arrays with the same parity of length produce an even total; different
parities produce an odd total. The cut formula handles all four cases without
special-casing the individual array lengths.

### 3. From merging to binary search

Swap the inputs if needed so `nums1` is shorter, then let
`m = len(nums1)` and `n = len(nums2)` (`m <= n`).

**Start simple:** merge the arrays and take the middle value(s), which costs
`O(m + n)`. To do better, notice that we do not need the whole merged order.
We only need a cut that puts the correct number of values on the left.

The left side needs `L` values. Choose `i` from `nums1`; then `j` is forced:

```text
L = (m + n + 1) // 2
j = L - i
```

The search variable is the **count `i`**, not the median value. Fixing `L`
forces `j`, turning two cut positions into one search.

Because both inputs are sorted, only the four values beside the cuts matter.
The cut boundaries look like this:

```text
nums1: [... left1 | right1 ...]
nums2: [... left2 | right2 ...]
```

The split is valid when both cross-boundary checks hold:

```text
left1 <= right2
left2 <= right1
```

These local checks certify the whole split; ordering within each array already
holds. Once the cut is valid, the median comes from its edges:

| Combined size | Left partition size | Median |
|---:|---:|---|
| `2k + 1` | `k + 1` | `max(left1, left2)` |
| `2k` | `k` | `(max(left1, left2) + min(right1, right2)) / 2` |

#### Core idea: binary-search the cut, not the median

##### Why binary search fits

Binary search needs more than a yes/no check: a failed check must tell us which
direction can still contain a valid answer. Here, sortedness gives that
direction:

| Cut position | What fails | Meaning | Move |
|---|---|---|---|
| Too far left | `left2 > right1` | Too few values from `nums1` are on the left | Move `i` right |
| Valid | `left1 <= right2` and `left2 <= right1` | Both sides are correctly ordered | Stop |
| Too far right | `left1 > right2` | Too many values from `nums1` are on the left | Move `i` left |

As `i` increases, `left1` rises and `right2` falls. Once a cut is too far
right, every larger cut is too far right too. Likewise, once a cut is too far
left, every smaller cut is too far left. So the cuts are ordered:
**too far left → valid (possibly a range) → too far right**. That is the
monotonic pattern that lets us test the midpoint and discard half the options.

Search `i` from `0` to `m`, giving `O(log(min(m, n)))` time. Keeping `nums1`
shorter ensures `j` stays within `nums2`. At an array edge, use `-inf` or
`+inf` for the missing boundary value; the same checks still work.

### 4. Small cases as a checklist

| Case | Shorter array | Longer array | Combined size | Valid cut | Median |
|---|---|---|---:|---|---:|
| One number | `[]` | `[8]` | 1 | `i = 0, j = 1` | 8 |
| Two length-1 arrays | `[1]` | `[1]` | 2 | `i = 0 or 1` | 1 |
| One size-2 array | `[2]` | `[1, 3]` | 3 | `i = 1, j = 1` | 2 |
| Two size-2 arrays | `[1, 2]` | `[3, 4]` | 4 | `i = 1, j = 1` | 2.5 |
| Sizes 2 and 5 | `[2, 8]` | `[1, 3, 5, 7, 9]` | 7 | `i = 1, j = 3` | 5 |

### 5. Binary search, frame by frame

Find the median of:

```text
nums1 = [1, 2, 3, 10]
nums2 = [4, 5, 6, 7, 8]
```

There are `9` values, so the left partition must contain `5`. Search the
shorter array, `nums1`. Each `|` marks a cut; `i` and `j` count how many values
are to the left of the cuts.

**Frame 1 — try the middle cut**

```text
nums1: [1, 2 | 3, 10]       i = 2
nums2: [4, 5, 6 | 7, 8]     j = 3
```

`j = 5 - i = 3`. The boundary values are:

```text
left1 = 2    right1 = 3
left2 = 6    right2 = 7
```

`left2 <= right1` fails (`6 > 3`): too few values came from `nums1`.
Move the cut in `nums1` right: `low = i + 1 = 3`.

```text
Frame 1  -- move i right -->  Frame 2
```

**Frame 2 — try the new cut**

```text
nums1: [1, 2, 3 | 10]       i = 3
nums2: [4, 5 | 6, 7, 8]     j = 2
```

`left1 = 3`, `right1 = 10`, `left2 = 5`, and `right2 = 6`. Both checks hold:

```text
left1 <= right2    3 <= 6
left2 <= right1    5 <= 10
```

The cut is correctly ordered. The greatest value on the left is `5`, so the
median is `5`. No full merge is needed.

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
- **Key insight in ONE sentence:** Binary-search the partition index in the
  shorter array: sortedness tells us which way a bad cut must move, and the
  median comes from the values at the cut edges.
- **What blocked me:**
- **Where else can this idea be used?** Partition-based selection, such as
  finding the `k`th value across two sorted arrays; more broadly, binary
  search over a parameter with a monotonic feasibility check, such as capacity
  or threshold problems.
- **Re-solve dates:** +1 week / +1 month / +3 months

## Related Problems

- [LeetCode 88: Merge Sorted Array](../0088-merge-sorted-array/notes.md) — a linear-time merge provides the direct baseline before avoiding the full merge.
- [LeetCode 215: Kth Largest Element in an Array](../0215-kth-largest-element-in-an-array/notes.md) — general order-statistic selection; the median is a special rank.
- [LeetCode 295: Find Median from Data Stream](../0295-find-median-from-data-stream/notes.md) — maintains the middle order statistic as values arrive.
- [LeetCode 480: Sliding Window Median](../0480-sliding-window-median/notes.md) — maintains medians while values enter and leave a window.
- [LeetCode 2488: Count Subarrays With Median K](../2488-count-subarrays-with-median-k/notes.md) — counts subarrays satisfying a median condition.
- [LeetCode 462: Minimum Moves to Equal Array Elements II](../0462-minimum-moves-to-equal-array-elements-ii/notes.md) — a median minimizes total absolute distance in 1D.
- [LeetCode 296: Best Meeting Point](../0296-best-meeting-point/notes.md) — extends the 1D median idea to 2D Manhattan distance.
- [LeetCode 1478: Allocate Mailboxes](../1478-allocate-mailboxes/notes.md) — uses median-based costs for multiple 1D service centres.
- [LeetCode 1515: Best Position for a Service Centre](../1515-best-position-for-a-service-centre/notes.md) — contrasts the ordinary median with the 2D Euclidean geometric median.

## Variant Companion

The detailed variant studies live in the standalone Pólya-style project
[Median Variants Through Pólya's Method](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya).

This page keeps the main problem framework and canonical solution. The companion
repository provides `trace_median_sorted_arrays(nums1, nums2)` for inspecting
partition decisions, plus partition, merge, rank, access-model, data-quality,
weighted, dynamic, and approximation variants. Both implementations share the
same public contracts: at least one array must be non-empty, both arrays must
be non-decreasing, duplicates count separately, and even medians use the
overflow-safe arithmetic mean of the two central values.
