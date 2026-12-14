# Convex Hull Monotonic Chain

- Platform / link: Practice exercise / CSES Convex Hull
- Difficulty (site rating): Advanced geometry
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Build lower and upper hull chains using exact orientations.

## Use-Case Story

A survey team has scattered points marking equipment around a site and wants the shortest polygonal fence enclosing them all. Points inside the boundary do not affect the fence, so only the hull vertices matter.

## Problem Statement

- **Inputs / data:** A set of integer planar points.
- **Required result / objective:** The ordered vertices of the minimum convex polygon containing all points.
- **Constraints / evaluation criteria:** Handle duplicates and collinear boundary points according to the target problem.

## 1. Understand

- **Unknown:** The ordered vertices of the minimum convex polygon containing all points.
- **Given / data:** A set of integer planar points.
- **Condition / constraints:** Handle duplicates and collinear boundary points according to the target problem.
- **In my own words:** Build lower and upper hull chains using exact orientations.
- **Small example worked by hand:** For `(0,0), (2,0), (2,2), (0,2), (1,1)`, the hull is the four square corners in counterclockwise order; `(1,1)` is interior and is omitted.
- **Edge cases:** Coincident points, collinear points, one/two points.

## 2. Plan

- **Seen this or part of it before?**
- **Related problem I already solved:**
- **Simpler version I can solve first:** Convex hull of <= 3 points.
- **Brute force + complexity:** Enumerate candidate hull edges; O(n^3) reference approach.
- **Ideas tried that FAILED (and why):**
- **Key insight:** Sorting allows the lower and upper chains to discard points that make a non-left turn.

## 2b. Geometry / Physics Setup

- **Coordinate system, units, sign conventions:** Integer Cartesian coordinates; CCW positive.
- **Model and assumptions:** Points are exact.
- **Degenerate cases:** Duplicates, collinear points, zero-area hull.
- **Integer or floating point?** Integers with cross products.
- **Limiting / special cases:** All points on a line.
- **Checks:** Reversing or translating input leaves the geometric hull unchanged.

## 3. Carry Out

- **Algorithm steps:** Sort and deduplicate, scan left-to-right and right-to-left, popping turns that cannot lie on the selected boundary.
- **Why it is correct (invariant / proof sketch):** Each chain keeps the outer boundary of the processed sorted prefix; a clockwise turn or excluded collinear turn lies inside the eventual hull.
- **Code:** `solution.py`

## 4. Look Back

- **Stress test passed?** Focused edge cases are in `test_solution.py`.
- **Time / space complexity:** O(n log n) time from sorting and O(n) auxiliary space.
- **Alternative solutions:** Graham scan also uses sorting and orientation tests.
- **Key insight in ONE sentence:** Sorted points plus exact orientation tests build the boundary in linear scans.
- **What blocked me:**
- **Where else can this idea be used?** (link `patterns/geometry-primitives.md`)
- **Re-solve dates:** +1 week / +1 month / +3 months

## Verified behavior and limits

- `convex_hull` removes duplicate points and returns a counterclockwise hull without repeating the first vertex. With `include_collinear=False`, points strictly inside an edge are omitted; when all inputs are collinear and the option is enabled, all distinct points are returned in sorted order.
- Integer cross products make orientation decisions exact for the integer inputs in this API. Sorting dominates the O(n log n) time; the two chain scans are linear after sorting.
- Focused tests cover duplicates, one unique point, collinear input in both modes, and a square with an interior point (`pytest geometry/convex-hull-monotonic-chain/test_solution.py`).
