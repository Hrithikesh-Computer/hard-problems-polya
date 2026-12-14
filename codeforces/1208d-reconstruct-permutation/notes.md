# Restore Permutation

- Platform / link: Codeforces 1208D / https://codeforces.com/problemset/problem/1208/D
- Difficulty (site rating): 1900+
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Reconstruct a permutation from contributions of earlier values that are larger than the value at each position.

## Use-Case Story

An encoder stores, for every position, the sum of larger values that appear earlier. A decoder receives those summaries and must recover the original ordering without trying every permutation.

## Problem Statement

- **Inputs / data:** Prefix-sum-for-value array s; permutation length n.
- **Required result / objective:** A permutation `p` of `1..n` whose entries satisfy `s[i] = sum(p[j] for j < i if p[j] > p[i])`.
- **Constraints / evaluation criteria:** Recover the permutation from these prefix contributions.

## Visualized

For permutation `[2, 3, 1]`, the greater-valued elements preceding each
position contribute `[0, 0, 5]`: before `2` there are none, before `3` the
only value is smaller, and before `1` the values `2` and `3` sum to `5`.
Working backward from `s = [0, 0, 5]`, the remaining values `[1,2,3]` total
`6`; the final contribution `5` leaves prefix sum `1`, selecting `1`. The next
zero contribution selects `3` from remaining `[2,3]`, then `2` remains.

## 1. Understand

- **Unknown:** A permutation `p` whose entries satisfy `s[i] = sum(p[j] for j < i if p[j] > p[i])`.
- **Given / data:** Prefix-sum-for-value array s; permutation length n.
- **Condition / constraints:** `s[i]` sums the values greater than `p[i]` among positions before `i`.
- **In my own words:** Reconstruct a permutation from prefix contributions of earlier, larger values.
- **Small example worked by hand:**
- **Edge cases:** n = 1; s = all zero; s descending.

## 2. Plan

- **Seen this or part of it before?**
- **Related problem I already solved:**
- **Simpler version I can solve first:** Work from right to left on n <= 5.
- **Brute force + complexity:** Generate all permutations; O(n*n!).
- **Ideas tried that FAILED (and why):**
- **Key insight:**

## 3. Carry Out

- **Algorithm steps:** Maintain remaining values and their weighted prefix sums in a Fenwick tree. For each `s[i]`, find the value whose inclusive remaining prefix sum is `remaining_sum - s[i]`, then remove it.
- **Why it is correct (invariant / proof sketch):** Processing positions right to left, the remaining values are exactly those for positions `0..i`. The values greater than `p[i]` among them are precisely the earlier values counted by `s[i]`; therefore, the remaining values up through `p[i]` sum to `remaining_sum - s[i]`. Since values are positive, Fenwick binary lifting finds that unique prefix endpoint.
- **Code:** `solution.py`; brute force: `brute.py`

## 4. Look Back

- **Stress test passed?**
- **Time / space complexity:** `O(n log n)` time and `O(n)` auxiliary space.
- **Invalid inputs:** Reject negative prefix contributions, sums exceeding the remaining total, and values that do not match a remaining-prefix sum.
- **Alternative solutions:**
- **Key insight in ONE sentence:**
- **What blocked me:**
- **Where else can this idea be used?**
- **Re-solve dates:** +1 week / +1 month / +3 months
