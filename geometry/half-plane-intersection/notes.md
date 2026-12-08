# Half-Plane Intersection

- Platform / link: Practice / geometry tag
- Difficulty (site rating): Out-of-the-ordinary advanced geometry
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Sweep constraint lines into a bounded convex feasible region.

## Use-Case Story

A robot must remain inside several directional safety boundaries, each described by a linear inequality. Their intersection is the region where every safety rule holds at once.

## Problem Statement

- **Inputs / data:** Linear inequalities of the form a*x + b*y <= c.
- **Required result / objective:** The convex polygon formed by intersecting directed half-planes.
- **Constraints / evaluation criteria:** Preserve exactness or state a robust epsilon policy.

## 1. Understand

- Unknown: The convex polygon formed by intersecting directed half-planes.
- Given / data: Linear inequalities of the form a*x + b*y <= c.
- Condition / constraints: Preserve exactness or state a robust epsilon policy.
- In my own words: Sweep constraint lines into a bounded convex feasible region.
- Small example worked by hand:
- Edge cases: Parallel constraints, redundant constraints, empty/interior-unbounded regions.

## 2. Plan

- Simplest special case: Three axis-aligned inequalities.
- Brute force: Pairwise line intersections, then test every candidate against all constraints.
- Key insight:

## 2b. Geometry / Physics Setup

- Coordinate system: Euclidean 2D.
- Sign conventions: Half-plane is a*x+b*y <= c.
- Degenerate cases: Parallel, duplicate, coincident, and redundant lines.
- Integer or floating point? Prefer exact rational intersections; otherwise use eps consistently.
- Checks: Bounding-box validity, line-line intersection degeneracy, unbounded detection.

## 3. Carry Out

- Algorithm steps:
- Why it is correct:
- Code: `solution.py`; brute force: `brute.py`

## 4. Look Back

- Stress test passed?
- Time / space complexity:
- Alternative alternatives:
- Re-solve dates: +1 week / +1 month / +3 months
