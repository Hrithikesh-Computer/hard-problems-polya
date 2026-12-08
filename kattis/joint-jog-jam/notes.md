# Joint Jog Jam

- Platform / link: Kattis / https://open.kattis.com/problems/jointjogjam
- Difficulty (site rating): Moderate but with a surprising geometric invariant (verify)
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Compute the greatest distance between matching-time positions along two segments.

## Use-Case Story

Two runners travel along straight routes over the same time interval. A race analyst wants to know the greatest distance between them at any matching time, not the distance between unrelated points on their routes.

## Problem Statement

- **Inputs / data:** Start and end coordinates of each runner.
- **Required result / objective:** Maximum stopping distance between two runners after an independent walk.
- **Constraints / evaluation criteria:** The walkers may follow straight segments independently.

## 1. Understand

- Unknown: Maximum stopping distance between two runners after an independent walk.
- Given / data: Start and end coordinates of each runner.
- Condition / constraints: The walkers may follow straight segments independently.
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

- Algorithm steps:
- Why it is correct:
- Code: `solution.py`; brute force: `brute.py`

## 4. Look Back

- Stress test passed?
- Time / space complexity:
- Re-solve dates: +1 week / +1 month / +3 months
