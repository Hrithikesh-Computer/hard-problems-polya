# Convex Hull

- Platform / link: Kattis / https://open.kattis.com/problems/convexhull
- Difficulty (site rating): 7.0
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Find the smallest convex polygon containing every point.

## Use-Case Story

A mapping tool receives many boundary and interior landmarks and must draw the outer fence around the entire site. The hull gives the boundary while discarding points that cannot affect it.

## Problem Statement

- **Inputs / data:** Multiple integer coordinate points, grouped into test cases, with n = 0 ending input.
- **Required result / objective:** The boundary vertices of the convex hull of all input points.
- **Constraints / evaluation criteria:** Remove interior and duplicate points; preserve the required output format.

## Visualized

For points `(0,0), (2,0), (2,2), (0,2), (1,1)`, the boundary is the square
`(0,0) → (2,0) → (2,2) → (0,2)`. The interior point `(1,1)` is not a hull
vertex, and the duplicate of a corner, if present, would not add another
boundary vertex.

## 1. Understand

- **Unknown:** The boundary vertices of the convex hull of all input points.
- **Given / data:** Multiple integer coordinate points, grouped into test cases, with n = 0 ending input.
- **Condition / constraints:** Remove interior and duplicate points; preserve the required output format.
- **In my own words:** Find the smallest convex polygon containing every point.
- **Small example worked by hand:**
- **Edge cases:** Duplicate points, collinear boundary points, one point, two points.

## 2. Plan

- **Seen this or part of it before?**
- **Related problem I already solved:**
- **Simpler version I can solve first:** Convex hull for three distinct points.
- **Brute force + complexity:** Test every point pair as an edge; O(n^3) with extra checks.
- **Ideas tried that FAILED (and why):**
- **Key insight:**

## 2b. Geometry / Physics Setup

- **Coordinate system, units, sign conventions:** Integer Cartesian coordinates; CCW orientation positive.
- **Model and assumptions:** Points are exact positions.
- **Degenerate cases:** Duplicate points, collinear points, point/segment hulls.
- **Integer or floating point?** Integer; use exact cross products.
- **Limiting / special cases:** n = 1, n = 2.
- **Checks:** Symmetry, translation, duplicate point removal.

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
- **Where else can this idea be used?** (link `patterns/convex-hull-sweep-line.md`)
- **Re-solve dates:** +1 week / +1 month / +3 months
