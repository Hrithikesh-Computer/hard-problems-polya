# Greedy Shopping

- Platform / link: Codeforces 1439C / https://codeforces.com/problemset/problem/1439/C
- Difficulty (site rating): 2300–2600 candidate (verify)
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## 1. Understand

- Unknown: Handle prefix-min updates and repeated shop purchases under a moving budget.
- Given / data: Nonincreasing? The operation transforms a suffix and purchases cheapest-prefix units.
- Condition / constraints: Dynamic range updates and prefix budget-dependent queries.
- In my own words: Support range chmin and count purchases while skipping stores too expensive for the current money.
- Small example worked by hand:
- Edge cases: All equal prices, superprices, x greater than all prefixes, repeated zero-budget purchases.

## 2. Plan

- Simplest special case: Static array and one purchase query.
- Brute force: Scan and update the suffix for each operation.
- Key insight:

## 3. Carry Out

- Algorithm steps:
- Why it is correct:
- Code: `solution.py`; brute force: `brute.py`

## 4. Look Back

- Stress test passed?
- Time / space complexity:
- Alternative solutions:
- Re-solve dates: +1 week / +1 month / +3 months
