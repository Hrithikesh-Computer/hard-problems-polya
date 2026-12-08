# Convex Holes

- Platform / link: Project Euler 252 / https://projecteuler.net/problem=252
- Difficulty (site rating): 40%+ (verify)
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Find the largest empty convex hole among a pseudo-random point set.

## Use-Case Story

Given a scattered set of generated points, a geometer looks for the largest convex polygon whose vertices come from the set and whose interior contains no other point. It is the largest empty “hole” that can be formed from the available locations.

## Problem Statement

- **Inputs / data:** The generated point set (or the complete problem data pattern).
- **Required result / objective:** Largest-area convex polygon whose vertices are selected from the given point set and contains no other point.
- **Constraints / evaluation criteria:** Enumerate points efficiently and use exact area predicates.

## 1. Understand

- Unknown: Largest-area convex polygon whose vertices are selected from the given point set and contains no other point.
- Given / data: The generated point set (or the complete problem data pattern).
- Condition / constraints: Enumerate points efficiently and use exact area predicates.
- In my own words: Find the largest empty convex hole among a pseudo-random point set.
- Small example worked by hand:
- Edge cases: Collinear triples, duplicate projections, hole of 3 points.

## 2. Plan

- Simplest special case: Exhaustive triangles for a tiny set.
- Brute force: Enumerate every subset and test convexity/emptiness.
- Key insight:

## 2b. Geometry / Physics Setup

- Coordinate system: Integer Cartesian coordinates.
- Sign conventions: Positive cross-product means counterclockwise.
- Degenerate cases: Collinear triples, boundary points, duplicate coordinates.
- Integer or floating point? Integers and cross products only.
- Checks: Known small point sets, area sign reversal, symmetry, exact no-interior test.

## 3. Carry Out

- Algorithm steps:
- Why it is correct:
- Code: `solution.py`; brute force: `brute.py`

## 4. Look Back

- Stress test passed?
- Time / space complexity:
- Alternative solutions:
- Re-solve dates: +1 week / +1 month / +3 months
