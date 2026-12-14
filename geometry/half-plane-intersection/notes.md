# Half-Plane Intersection

- Platform / link: Practice / geometry tag
- Difficulty (site rating): Out-of-the-ordinary advanced geometry
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Enumerate the vertices of a bounded convex feasible region from linear inequalities.

## Use-Case Story

A robot must remain inside several directional safety boundaries, each described by a linear inequality. Their intersection is the region where every safety rule holds at once.

## Problem Statement

- **Inputs / data:** Linear inequalities of the form a*x + b*y <= c.
- **Required result / objective:** The convex polygon formed by intersecting directed half-planes.
- **Constraints / evaluation criteria:** Preserve exactness or state a robust epsilon policy.

## Visualized

The four inequalities `-x <= 0`, `x <= 2`, `-y <= 0`, and `y <= 1` describe
the rectangle `0 <= x <= 2`, `0 <= y <= 1`. Intersections of adjacent
boundaries give vertices `(0,0)`, `(2,0)`, `(2,1)`, and `(0,1)`, all satisfying
all four inequalities. Their convex hull is the feasible polygon.

## 1. Understand

- Unknown: The convex polygon formed by intersecting directed half-planes.
- Given / data: Linear inequalities of the form a*x + b*y <= c.
- Condition / constraints: Preserve exactness or state a robust epsilon policy.
- In my own words: Find feasible pairwise boundary intersections and order the resulting polygon vertices.
- Small example worked by hand:
- Edge cases: Parallel constraints, redundant constraints, empty/interior-unbounded regions.

## 2. Plan

- Simplest special case: Three axis-aligned inequalities.
- Algorithm: Pairwise line intersections, then test every candidate against all constraints.
- Key insight: A bounded polygon's vertices are feasible intersections of pairs of its boundary lines.

## 2b. Geometry / Physics Setup

- Coordinate system: Euclidean 2D.
- Sign conventions: Half-plane is a*x+b*y <= c.
- Degenerate cases: Parallel, duplicate, coincident, and redundant lines.
- Integer or floating point? Prefer exact rational intersections; otherwise use eps consistently.
- Checks: Bounding-box validity, line-line intersection degeneracy, unbounded detection.

## 3. Carry Out

- Algorithm steps: Reject unbounded normal configurations; enumerate nonparallel pair intersections; retain those satisfying every inequality; take their convex hull.
- Why it is correct: Every vertex is the intersection of at least two active boundary lines; checking all constraints filters out non-feasible intersections, and their convex hull orders the feasible vertices.
- Code: `solution.py`

## 4. Look Back

- Stress test passed? Focused bounded, empty, unbounded, and degenerate cases are in `test_solution.py`.
- Time / space complexity: O(m^3) time and O(m^2) candidate storage.
- Alternative alternatives:
- Re-solve dates: +1 week / +1 month / +3 months

## Verified behavior and limits

- Inputs use the closed inequalities `a*x + b*y <= c`; exact `Fraction` inputs retain exact intersections. Zero-normal constraints with negative `c` are infeasible; nonnegative zero-normal constraints are redundant.
- The routine returns vertices only for feasible, bounded regions with nonzero area. It returns `None` for empty, unbounded, and lower-dimensional feasible regions; these cases are intentionally not distinguished.
- Boundedness is checked by sorting nonzero constraint-normal directions and verifying every circular angular gap is strictly less than 180 degrees. Pairwise line intersections and feasibility checks take O(m^3) time in the worst case and O(m^2) candidate storage for m constraints.
- Focused tests verify an exact rational rectangle plus boundedness, infeasibility, and a contradictory zero-normal constraint (`pytest geometry/half-plane-intersection/test_solution.py`).
