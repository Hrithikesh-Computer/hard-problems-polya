# Best Position for a Service Centre

- Platform / link: LeetCode 1515 / https://leetcode.com/problems/best-position-for-a-service-centre/
- Difficulty (site rating): Hard (verify)
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Find a geometric median of a point set.

## Use-Case Story

A delivery service is choosing one depot for customers at known map coordinates. It wants to minimize the total straight-line distance customers travel to the depot.

## Problem Statement

- **Inputs / data:** Integer 2D customer positions.
- **Required result / objective:** A point minimizing the sum of Euclidean distances to weighted customer coordinates.
- **Constraints / evaluation criteria:** Return a centre within the required numerical tolerance.

## 1. Understand

- Unknown: A point minimizing the sum of Euclidean distances to weighted customer coordinates.
- Given / data: Integer 2D customer positions.
- Condition / constraints: Return a centre within the required numerical tolerance.
- In my own words: Find a geometric median of a point set.
- Small example worked by hand:
- Edge cases: Coincident points, collinear points, one/two points, symmetric layouts.

## 2. Plan

- Seen this or part of it before?
- Related problem I already solved:
- Simplest special case: One point; answer is exactly that point.
- Brute force: Grid search or repeated all-pair candidate evaluation.
- Key insight:

## 2b. Geometry / Physics Setup

- Coordinate system: 2D Cartesian in problem units.
- Model: Customers are fixed weighted (or unit-weight) points; centre is unconstrained.
- Degenerate cases: Coincident locations, collinear layouts.
- Integer or floating point? Floating point; use 1e-7 tolerance and avoid ties at precision limits.
- Checks: Translation/rotation invariance, symmetry, known small cases, convergence as step halves.

## 3. Carry Out

- Algorithm steps:
- Why it is correct:
- Code: `solution.py`; brute force: `brute.py`

## 4. Look Back

- Stress test passed?
- Time / space complexity:
- Alternative solutions: Gradient descent, Weiszfeld iteration, ternary search over dimensions.
- Key insight in ONE sentence:
- Re-solve dates: +1 week / +1 month / +3 months
