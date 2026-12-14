# Ai + Bj + Ck = X

- Platform / link: AtCoder ABC315 G / https://atcoder.jp/contests/abc315/tasks/abc315_g
- Difficulty (site rating): 550 points / ABC G
- Date started: 2026-12-06 | Date solved:
- Hint ladder level reached (0–4):

## Introduction

Fix `i`, then count pairs `(j,k)` on a bounded linear Diophantine line.

## Use-Case Story

A planner has three bounded integer choices, each contributing a fixed multiple to a total. They need to count how many combinations land on one target while respecting the same upper bound for every choice.

## Problem Statement

- **Inputs / data:** Integers `N`, `A`, `B`, `C`, `X`.
- **Required result / objective:** Number of integer triples `(i,j,k)` with `1 <= i,j,k <= N` satisfying `A*i+B*j+C*k=X`.
- **Constraints / evaluation criteria:** `N <= 1e6`, coefficients up to `1e9`, `X <= 3e15`; direct triples do not fit.

## Visualized

Take `N = 3`, `(A,B,C) = (1,2,3)`, and `X = 6`. Since each index is at least
`1`, the smallest possible sum is `1 + 2 + 3 = 6`, attained by exactly
`(i,j,k) = (1,1,1)`. Thus this instance has one valid triple; any index above
`1` makes the sum larger.

## 1. Understand

- **Unknown:** Number of integer triples `(i,j,k)` with `1 <= i,j,k <= N` satisfying `A*i+B*j+C*k=X`.
- **Given / data:** Integers `N`, `A`, `B`, `C`, `X`.
- **Condition / constraints:** `N <= 1e6`, coefficients up to `1e9`, `X <= 3e15`; direct triples do not fit.
- **In my own words:** Fix `i`, then count pairs `(j,k)` on a bounded linear Diophantine line.
- **Small example worked by hand:** `N=5,A=3,B=1,C=5,X=15` gives 3 triples.
- **Edge cases:** Below-minimum sums, above-maximum sums, modular infeasibility, `B` or `C` common factors.

## 2. Plan

- **Seen this or part of it before?** Modular linear congruences.
- **Simpler version:** Fix both `i,j` and test whether `k` is in range.
- **Brute force:** `brute.py` enumerates `(i,j)` and counts only an integral in-range `k`; O(N^2) time.
- **Key insight:** For a fixed `i,j`, `k=(X-A*i-B*j)/C` has at most one value; for fixed `i`, count `j` whose remainder modulo `C` is compatible.

## 3. Carry Out

- **Algorithm steps:** Iterate `i`; derive bounds for `j`; count the arithmetic progression of `j` satisfying congruence `B*j ≡ X-A*i (mod C)`.
- **Why it is correct:** Every valid triple has one `i`; transforming the remaining equation reduces to a linear congruence, and the bounds determine exactly the possible `j` values.
- **Code:** `solution.py`; brute force: `test_solution.py`

## 4. Look Back

- **Stress test passed?** Random exhaustive triples for small `N`.
- **Time / space complexity:** `O(N * log C)`; `O(1)` extra space.
- **Alternative solutions:** Floor-sum or general linear Diophantine enumeration.
- **Key insight in ONE sentence:** Fix `i`, then count an arithmetic progression of valid `j` values.
- **Re-solve dates:** +1 week / +1 month / +3 months
