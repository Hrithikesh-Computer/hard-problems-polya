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
- **Small example worked by hand:**
- **Edge cases:** Coincident points, collinear points, one/two points.

## 2. Plan

- **Seen this or part of it before?**
- **Related problem I already solved:**
- **Simpler version I can solve first:** Convex hull of <= 3 points.
- **Brute force + complexity:** Enumerate candidate hull edges; O(n^3).
- **Ideas tried that FAILED (and why):**
- **Key insight:**

## 2b. Geometry / Physics Setup

- **Coordinate system, units, sign conventions:** Integer Cartesian coordinates; CCW positive.
- **Model and assumptions:** Points are exact.
- **Degenerate cases:** Duplicates, collinear points, zero-area hull.
- **Integer or floating point?** Integers with cross products.
- **Limiting / special cases:** All points on a line.
- **Checks:** Reversing or translating input leaves the geometric hull unchanged.

## 3. Carry Out

- **Algorithm steps:**
- **Why it is correct (invariant / proof sketch):**
- **Code:** `solution.py`; brute force: `brute.py`

## 4. Look Back

- **Stress test passed?**
- **Time / space complexity:**
- **Alternative solutions:**
- **Key insight in ONE sentence:**
- **What blocked me:**
- **Where else can this idea be used?** (link `patterns/geometry-primitives.md`)
- **Re-solve dates:** +1 week / +1 month / +3 months
