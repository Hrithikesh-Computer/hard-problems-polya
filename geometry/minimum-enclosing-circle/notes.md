# Minimum Enclosing Circle

- Platform / link: Own out-of-box geometry challenge
- Difficulty: Advanced computational geometry

## Introduction

The task is: Smallest circle containing every point.

## Use-Case Story

A radio operator needs one circular coverage area that contains every receiver location. The smallest such circle minimizes the required range while still covering the entire set.

## Problem Statement

- **Inputs / data:** A finite set of 2D points.
- **Required result / objective:** Smallest circle containing every point.
- **Constraints / evaluation criteria:** Avoid O(n!); handle floating-point points and degeneracy.

## Understand

- Unknown: Smallest circle containing every point.
- Given: A finite set of 2D points.
- Constraint: Avoid O(n!); handle floating-point points and degeneracy.
- Small example: For `(0,0)`, `(4,0)`, `(0,3)`, the hypotenuse has length `5`, so the minimum circle is centered at its midpoint `(2, 1.5)` with radius `2.5`.
- Edge cases: Collinear, duplicate, contained, one point.

## Plan

- Simpler version: One, two, or three points.
- Brute force: Enumerate diameter circles and circumcircles.
- Key insight: The solution is determined by at least two boundary points or three boundary points; randomized incremental construction makes expected O(n).

## Carry Out

- Algorithm steps: Shuffle a copy using a fixed seed; when a point is outside the current circle, rebuild the support circle from the active one-, two-, or three-point constraints.
- Why correct: The nested incremental updates maintain a circle containing all points processed so far; a minimum circle in the plane is supported by at most three points.
- Code: `solution.py`; brute: `brute.py`

## Look Back

- Stress test: randomized points against brute force.
- Complexity: expected O(n), O(n) storage.
- Test result: Seeded small point sets are compared to the exhaustive reference in `test_solution.py`.

## Verified behavior and limits

- `minimum_enclosing_circle` requires at least one point, returns a center-radius pair, and shuffles a copy with a fixed seed so calls are reproducible without changing the caller's list.
- The incremental construction has expected O(n) time under a random input permutation; worst-case time can be quadratic. Floating-point containment uses an absolute `1e-9` tolerance; calculations use ordinary double precision, not exact predicates.
- A three-point support set falls back to the diameter of its farthest pair only when its translated determinant is exactly zero. Circumcenters are computed from coordinate differences to reduce cancellation. Focused tests cover collinear and tiny acute inputs and compare seeded small integer-coordinate sets with the brute-force reference (`pytest geometry/minimum-enclosing-circle/test_solution.py`).
