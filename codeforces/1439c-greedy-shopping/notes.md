# Greedy Shopping

- Platform / link: Codeforces 1439C / https://codeforces.com/problemset/problem/1439C
- Difficulty (site rating): 2300+
- Date started: 2026-12-06 | Date solved: 2026-12-06 | Total time:
- Hint ladder level reached (0–4): 0

## Introduction

Maintain prices with lazy range changes and greedily buy products while enough money remains.

## Use-Case Story

An online shop periodically lowers prices across a range of products. Customers then arrive with a budget and starting shelf position; the system must count how many consecutive products they can buy while updating prices efficiently.

## Problem Statement

- **Inputs / data:** $n$ initial prices, $q$ updates or purchase operations.
- **Required result / objective:** Range chmin prices and count products affordable during successive purchases.
- **Constraints / evaluation criteria:** Range updates use minimum; purchase queries consume money left-to-right.

## 1. Understand

- Unknown: Range chmin prices and count products affordable during successive purchases.
- Given / data: $n$ initial prices, $q$ updates or purchase operations.
- Conditions / constraints: Range updates use minimum; purchase queries consume money left-to-right.
- In my own words: Maintain prices with lazy range changes and greedily buy products while enough money remains.
- Small example: `[10, 9, 8]`, apply `chmin(7)` to all three prices to get `[7,7,7]`; a purchase starting at the first item with budget `30` buys all three for `21`, leaving `9`.
- Edge cases: Empty input, no money, all equal prices, updates that do not reduce a range.

## 2. Plan

- Brute force: Apply each chmin or scan from the left for every purchase.
- Key insight: Lazy segment-tree intervals summarize minimum, maximum, and sum. Skip intervals too expensive; when the whole interval fits, buy it directly.

## 3. Carry Out

- Algorithm steps: Build the tree; propagate range chmin lazily; recurse purchase queries from the requested index.
- Why it is correct: Range flags preserve exact values; the sum optimization buys a whole segment only when every stored value is affordable with the remaining sum.
- Code: `solution.py`; brute force: `brute.py`
- Complexity: Build $O(n)$; range chmin $O(\log n)$ amortized; purchase $O(\log n)$ amortized; space $O(n)$.

## 4. Look Back

- Stress test passed: Random differential tests plus edge cases against `brute.py`.
- Alternative solutions: Linear purchase scan with range-chmin data structures.
- Key insight in one sentence: Keep lazy range extrema and sums so greedy purchase recursion can skip or consume entire intervals.
- Re-solve dates: +1 week / +1 month / +3 months
