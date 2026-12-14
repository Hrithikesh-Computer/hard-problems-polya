# Convex Holes

- Platform / link: Project Euler 252 / https://projecteuler.net/problem=252
- Difficulty (site rating): 80%
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Find the largest empty convex hole among a pseudo-random point set.

## Use-Case Story

Given a scattered set of generated points, a geometer looks for the largest convex polygon whose vertices come from the set and whose interior contains no other point. It is the largest empty “hole” that can be formed from the available locations.

## Problem Statement

- **Inputs / data:** The first 500 points from the problem's specified quadratic pseudorandom sequence.
- **Required result / objective:** Largest-area convex polygon with vertices from the point set and no other supplied points in its interior; other points may lie on the perimeter.
- **Constraints / evaluation criteria:** Return the area to one decimal place. Use exact integer orientation and area predicates.

## Visualized

For the toy points `(0,0), (2,0), (2,2), (0,2), (1,1)`, the square has area
`4` but is not empty because `(1,1)` is strictly inside it. The triangle with
vertices `(0,0), (2,0), (0,2)` has area `2`; `(1,1)` lies on its boundary, which
is allowed. This is a valid candidate, not necessarily the largest hole for
arbitrary point sets.

## 1. Understand

- Unknown: Maximum area of an empty convex polygon selected from 500 generated integer points.
- Given / data: The exact recurrence, seed, coordinate modulus, and coordinate shift from the Project Euler statement.
- Condition / constraints: Interior points invalidate a polygon but perimeter points are allowed; area calculations can stay exact until final division by two.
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

- Algorithm steps: For each candidate lowest polygon vertex, sort the remaining points by exact polar order. Precompute bitmasks of points strictly left of each directed edge; an empty fan triangle has an empty intersection of its three left masks. Dynamic programming extends empty fan triangles while enforcing strict convex turns. Points on the perimeter are allowed; points on internal fan diagonals are rejected.
- Why it is correct: Every convex polygon has a unique lowest vertex and a fan triangulation from that vertex. If the polygon is empty, every fan triangle has empty interior; conversely, empty fan triangles with strict convex turns form an empty convex polygon. The DP maximizes the sum of doubled triangle areas, which equals the polygon's doubled area.
- Code: `solution.py`; brute force: `brute.py`

## 4. Look Back

- Stress test passed? Yes: exact DP matches a subset-enumeration oracle on seeded tiny sets, the published 20-point example gives 1049694.5, and the 500-point input gives 104924.0.
- Time / space complexity: O(n^4) worst-case time for per-anchor triangle and chain transitions; O(n^2) stored edge masks, segment flags, and per-anchor DP state. Strictly interior tests use Python integer bitsets.
- Alternative solutions:
- Re-solve dates: +1 week / +1 month / +3 months
