# Everywhere is Sparser than Whole

- Platform / link: AtCoder ARC161 D / https://atcoder.jp/contests/arc161/tasks/arc161_d
- Difficulty (site rating): 500 points / ARC
- Date started: 2026-12-06 | Date solved:
- Hint ladder level reached (0–4):

## Introduction

Construct a cyclic unit-distance graph that remains sparser than the whole under every vertex subset.

## Use-Case Story

A network designer wants a graph whose overall edge density does not hide an unexpectedly dense subgroup. They construct a network where every proper subset remains sparser than the whole graph under the stated density rule.

## Problem Statement

- **Inputs / data:** `N >= 1`, `D >= 1`, and `D*N <= 5e4`.
- **Required result / objective:** Whether a simple graph with `N` vertices and `D*N` edges can satisfy strict density bounds for every nonempty proper vertex subset.
- **Constraints / evaluation criteria:** For every induced subset `X`, `E(X)/|X| < D`; whole density is exactly `D`.

## Visualized

For `N = 3`, `D = 1`, use the triangle on vertices `{0,1,2}`. It has
`D*N = 3` edges, so its whole density is `3/3 = 1`. Any proper two-vertex
subset contains at most one edge, giving density at most `1/2 < 1`; a
one-vertex subset has density `0`. This illustrates the strict subset bound.

## 1. Understand

- **Unknown:** Whether a simple graph with `N` vertices and `D*N` edges can satisfy strict density bounds for every nonempty proper vertex subset.
- **Given / data:** `N >= 1`, `D >= 1`, and `D*N <= 5e4`.
- **Condition / constraints:** For every induced subset `X`, `E(X)/|X| < D`; whole density is exactly `D`.
- **In my own words:** Construct a cyclic unit-distance graph that remains sparser than the whole under every vertex subset.
- **Edge cases:** `N=1`, odd/even `N`, maximum permitted `D`, exact edge count.

## 2. Plan

- **Simplest special case:** `N=3,D=1` is triangle; `D=1` for any odd? The construction uses circular offsets.
- **Brute force:** Enumerate all graph edge sets for tiny `N`.
- **Key insight:** Connect vertex `i` to `i+k mod N` for each `k=1..D`. This is simple iff `D <= (N-1)/2`.

## 3. Carry Out

- **Algorithm steps:** Reject `D > (N-1)/2`; otherwise add undirected circular-offset edges and deduplicate them.
- **Why it is correct:** The graph has `D*N` edges. Each circular layer has degree 2 except singleton induced artifacts, and the `k=1` Hamiltonian cycle makes every proper subset have density below 1; remaining layers contribute at most 1 per vertex/edge ratio.
- **Code:** `solution.py`; brute force: `brute.py`

## 4. Look Back

- **Stress test passed?** Edge-count and simplicity tests for small `N/D`.
- **Time / space complexity:** `O(N*D)`, `O(N*D)` output size.
- **Key insight in ONE sentence:** Circular-distance layers create exactly the desired whole density while keeping every induced proper subset one sparse layer behind.
- **Re-solve dates:** +1 week / +1 month / +3 months
