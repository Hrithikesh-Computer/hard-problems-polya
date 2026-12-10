# Restore Permutation

- Platform / link: Codeforces 1208D / https://codeforces.com/problemset/problem/1208/D
- Difficulty (site rating): 1900+
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Reconstruct a permutation from suffix contributions to the right of each position.

## Use-Case Story

An encoder stores, for every position, a summary of larger values that appear later. A decoder receives those summaries and must recover the original ordering without trying every permutation.

## Problem Statement

- **Inputs / data:** Prefix-sum-for-value array s; permutation length n.
- **Required result / objective:** A permutation whose prefix sums of elements strictly greater than each value equal the given array.
- **Constraints / evaluation criteria:** Recover a permutation from 1..n satisfying s[i] = sum of chosen values greater than p[i].

## 1. Understand

- **Unknown:** A permutation whose prefix sums of elements strictly greater than each value equal the given array.
- **Given / data:** Prefix-sum-for-value array s; permutation length n.
- **Condition / constraints:** Recover a permutation from 1..n satisfying s[i] = sum of chosen values greater than p[i].
- **In my own words:** Reconstruct a permutation from suffix contributions to the right of each position.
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
- **Why it is correct (invariant / proof sketch):** If `p[i]` is selected, the remaining values greater than it sum to `s[i]`; therefore, the remaining prefix through `p[i]` sums to `remaining_sum - s[i]`. Since remaining values are positive, Fenwick binary lifting finds that unique prefix endpoint.
- **Code:** `solution.py`; brute force: `brute.py`

## 4. Look Back

- **Stress test passed?**
- **Time / space complexity:** `O(n log n)` time and `O(n)` auxiliary space.
- **Invalid inputs:** Reject negative suffix sums, sums exceeding the remaining total, and values that do not match a remaining-prefix sum.
- **Alternative solutions:**
- **Key insight in ONE sentence:**
- **What blocked me:**
- **Where else can this idea be used?**
- **Re-solve dates:** +1 week / +1 month / +3 months
