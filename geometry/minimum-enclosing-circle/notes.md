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
- Small example: Three points on a right triangle; answer has hypotenuse as diameter.
- Edge cases: Collinear, duplicate, contained, one point.

## Plan

- Simpler version: One, two, or three points.
- Brute force: Enumerate diameter circles and circumcircles.
- Key insight: The solution is determined by at least two boundary points or three boundary points; randomized incremental construction makes expected O(n).

## Carry Out

- Algorithm steps:
- Why correct:
- Code: `solution.py`; brute: `brute.py`

## Look Back

- Stress test: randomized points against brute force.
- Complexity: expected O(n), O(n) storage.
