# Marsh Crossing

- Platform / link: Project Euler 607 / https://projecteuler.net/problem=607
- Difficulty (site rating): 40%+ (verify)
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Choose the fastest path across strips of different speeds.

## Use-Case Story

A traveler must cross several strips of marsh, where walking speed changes from one strip to the next. Choosing a route that is shortest in distance may not be fastest, so they optimize total travel time across the boundaries.

## Problem Statement

- **Inputs / data:** Region widths and walking speeds.
- **Required result / objective:** Optimal crossing time through concentric parallel speed regions.
- **Constraints / evaluation criteria:** Add Snell/refraction or use optimized piecewise path segments.

## 1. Understand

- Unknown: Optimal crossing time through concentric parallel speed regions.
- Given / data: Region widths and walking speeds.
- Condition / constraints: Add Snell/refraction or use optimized piecewise path segments.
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

- Algorithm steps:
- Why it is correct:
- Code: `solution.py`; brute force: `brute.py`

## 4. Look Back

- Stress test passed?
- Time / space complexity:
- Alternative solutions:
- Re-solve dates: +1 week / +1 month / +3 months
