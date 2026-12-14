# Joint Jog Jam

- Platform / link: Kattis / https://open.kattis.com/problems/jointjogjam
- Difficulty (site rating): 5.1
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Compute the greatest distance between matching-time positions along two segments.

## Use-Case Story

Two runners travel along straight routes over the same time interval. A race analyst wants to know the greatest distance between them at any matching time, not the distance between unrelated points on their routes.

## Problem Statement

- **Inputs / data:** Start and end coordinates of each runner.
- **Required result / objective:** Maximum distance between two runners at the same normalized time t in [0,1] while each travels along its given straight segment.
- **Constraints / evaluation criteria:** Both runners start at t=0 and reach their respective endpoints at t=1; maximize synchronized separation, not the distance between arbitrary points on the segments.

## Visualized

Let runner A move from `(0,0)` to `(2,0)` and runner B from `(2,1)` to
`(0,1)`. At normalized time `t`, their separation vector is
`(4t - 2, -1)`. Its length is `sqrt((4t-2)^2 + 1)`, which is largest on
`[0,1]` at either endpoint, with value `sqrt(5)`; at `t = 0.5` it is only `1`.
The runners must be compared at the same time.

## 1. Understand

- Unknown: Maximum synchronized distance between the runners.
- Given / data: Start and end coordinates of each runner.
- Condition / constraints: Positions are affine functions of the same normalized time t.
- In my own words: Compute the greatest distance between matching-time positions along two segments.
- Small example worked by hand:
- Edge cases: Identical motion, coincident endpoints, perpendicular paths.

## 2. Plan

- Simplest special case: Both runners are stationary or move identically.
- Brute force: Sample continuous time densely.
- Key insight:

## 2b. Geometry / Physics Setup

- Coordinate system: 2D Euclidean.
- Model: Linear motion in problem-normalized time; both endpoints correspond to t=0 and t=1.
- Floating point: Squared Euclidean distance and exact rational coefficients are preferable.
- Checks: Convexity of distance squared; endpoints and vertex cases.

## 3. Carry Out

- Algorithm steps: The relative position is `d + t*v`; squared separation is a convex quadratic. Evaluate its endpoints and its clamped stationary point (the minimum for nonconstant relative velocity), then take the largest distance.
- Why it is correct: A convex quadratic on a closed interval attains its maximum at an endpoint. Including the clamped vertex is harmless and makes the stationary candidate explicit.
- Code: `solution.py`; brute force: `brute.py`

## 4. Look Back

- Stress test passed? Known synchronized-motion and stationary cases pass.
- Time / space complexity: O(1) time and space.
- Re-solve dates: +1 week / +1 month / +3 months
