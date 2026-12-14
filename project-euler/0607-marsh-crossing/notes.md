# Marsh Crossing

- Platform / link: Project Euler 607 / https://projecteuler.net/problem=607
- Difficulty (site rating): 20%
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Choose the fastest path across strips of different speeds.

## Use-Case Story

A traveler must cross several strips of marsh, where walking speed changes from one strip to the next. Choosing a route that is shortest in distance may not be fastest, so they optimize total travel time across the boundaries.

## Problem Statement

- **Inputs / data:** Region widths and walking speeds.
- **Required result / objective:** Minimum travel time from A to B across five parallel marsh strips and the surrounding normal terrain; report ten decimal places.
- **Constraints / evaluation criteria:** Speeds are 10, 9, 8, 7, 6, 5, and 10 leagues/day. The total endpoint displacement is 100 leagues due east and the marsh boundaries are diagonal.

## Visualized

For a tiny two-strip version with widths `w₁ = w₂ = 1`, speeds `v₁ = 1` and
`v₂ = 2`, and total tangential displacement `S = 0`, the constraint forces
`z₁ + z₂ = 0`. Symmetry of the widths and the strictly convex travel-time
objective gives the optimum `z₁ = z₂ = 0`; travel time is
`1/1 + 1/2 = 1.5` days. Different widths or speeds can make nonzero tangential
segments faster, which is why the full problem optimizes the crossing points.

## 1. Understand

- Unknown: Optimal crossing time through concentric parallel speed regions.
- Given / data: Region widths and walking speeds.
- Condition / constraints: Each segment has fixed normal displacement and a variable tangential displacement; all tangential displacements sum to the endpoint displacement in the rotated coordinate frame.
- In my own words: Choose the fastest path across strips of different speeds.
- Small example worked by hand:
- Edge cases: Equal speeds, no middle strips, symmetric boundaries.

## 2. Plan

- Simplest special case: One strip; a straight perpendicular or oblique path.
- Brute force: Dense numerical grid over crossing angles.
- Key insight:

## 2b. Geometry / Physics Setup

- Coordinate system: x horizontal, y perpendicular to strip boundaries.
- Model: Constant speed in each horizontal strip; no acceleration.
- Degenerate cases: Equal neighboring speeds, grazing incidence.
- Floating point: Use a tight tolerance and verify Fermat/Snell conditions.
- Checks: Dimensional analysis, limiting cases, symmetry, convergence under step halving.

## 3. Carry Out

- Algorithm steps: Rotate axes to align with strip normal/tangent. For each strip, minimize `sqrt(w_i^2 + z_i^2) / v_i` subject to `sum(z_i)=S`. The Lagrange multiplier imposes `z_i / (v_i * sqrt(w_i^2+z_i^2)) = lambda`; solve the monotone sum constraint by bisection and sum segment travel times.
- Why it is correct: The objective is strictly convex in the segment tangential displacements, so the first-order condition identifies the unique minimum. Its multiplier equation is monotone in lambda; bisection finds the unique feasible multiplier to numerical precision.
- Code: `solution.py`; brute force: `brute.py`

## 4. Look Back

- Stress test passed? Equal-speed geometry, zero tangential displacement, invalid dimensions, and the published result rounded to ten decimal places are tested.
- Time / space complexity: O(k * I) time and O(k) space for k strips and I bisection iterations.
- Alternative solutions:
- Re-solve dates: +1 week / +1 month / +3 months
