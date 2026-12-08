# 1D Poisson: Jacobi vs Conjugate Gradient

- Platform / link: Own mini-project
- Difficulty (site rating): Advanced numerical methods
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Discretize a boundary-value problem and study iterative linear algebra.

## Use-Case Story

An engineer models a steady one-dimensional temperature or potential profile from its source term and fixed endpoint values. They discretize the domain, then compare iterative solvers by residual and convergence as the grid is refined.

## Problem Statement

- **Inputs / data:** Grid spacing, forcing, Dirichlet boundaries.
- **Required result / objective:** Solve -u''=f under boundary conditions and compare linear solvers.
- **Constraints / evaluation criteria:** Convergence and residual thresholds; compare on increasing grids.

## 1. Understand

- Unknown: Solve -u''=f under boundary conditions and compare linear solvers.
- Given / data: Grid spacing, forcing, Dirichlet boundaries.
- Condition / constraints: Convergence and residual thresholds; compare on increasing grids.
- In my own words: Discretize a boundary-value problem and study iterative linear algebra.
- Small example worked by hand:
- Edge cases: f=0, homogeneous boundary values, highly oscillatory forcing.

## 2. Plan

- Simplest special case: 2-point mesh with exact linear solution.
- Brute force: Dense Gaussian elimination for a reference solution.
- Key insight:

## 2b. Geometry / Physics Setup

- Coordinate system: 1D interval [0,1] with evenly spaced nodes.
- Model: Steady diffusion/Poisson equation.
- Floating point: Use residual norm and grid-refinement convergence.
- Checks: Dimensional consistency, exact sinusoidal source, symmetry, energy norm decrease.

## 3. Carry Out

- Algorithm steps:
- Why it is correct:
- Code: `solution.py`; brute force: `brute.py`

## 4. Look Back

- Stress test passed?
- Time / space complexity:
- Re-solve dates: +1 week / +1 month / +3 months
