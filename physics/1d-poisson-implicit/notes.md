# 1D Poisson Jacobi Iteration

- Platform / link: Own mini-project
- Difficulty (site rating): Advanced numerical methods
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Build a one-dimensional Poisson matrix and apply fixed-count Jacobi iteration.

## Use-Case Story

An engineer constructs the standard tridiagonal matrix for a one-dimensional Dirichlet problem and checks a Jacobi approximation using its residual.

## Problem Statement

- **Inputs / data:** Grid spacing, forcing, Dirichlet boundaries.
- **Required result / objective:** A fixed-count Jacobi iterate and its residual norm.
- **Constraints / evaluation criteria:** The caller controls iteration count; the helper does not test convergence or include grid-spacing scaling.

## Visualized

For two unknowns, the unscaled Poisson matrix is `A = [[2, -1], [-1, 2]]`.
With right-hand side `[1, 1]` and old iterate `[0, 0]`, one simultaneous
Jacobi update gives `x₁ = (1 + 0)/2 = 0.5` and `x₂ = (1 + 0)/2 = 0.5`.
The new vector is `[0.5, 0.5]`; its residual is
`A*x - rhs = [-0.5, -0.5]`, with Euclidean norm `sqrt(0.5)`.

## 1. Understand

- Unknown: A Jacobi iterate approximating the solution of a finite-difference Poisson system.
- Given / data: Grid spacing, forcing, Dirichlet boundaries.
- Condition / constraints: The caller controls iteration count and right-hand-side scaling.
- In my own words: Apply Jacobi iteration to the standard one-dimensional Poisson matrix.
- Small example worked by hand:
- Edge cases: f=0, homogeneous boundary values, highly oscillatory forcing.

## 2. Plan

- Simplest special case: 2-point mesh with exact linear solution.
- Reference check: Construct a right-hand side from a known small-system solution and verify its residual.
- Key insight: Each Jacobi update uses the previous iterate's neighboring values, so all components update simultaneously.

## 2b. Geometry / Physics Setup

- Coordinate system: 1D interval [0,1] with evenly spaced nodes.
- Model: Steady diffusion/Poisson equation.
- Floating point: Use residual norm and grid-refinement convergence.
- Checks: The residual is measured in the Euclidean norm; the test constructs a right-hand side from a known solution.

## 3. Carry Out

- Algorithm steps: For each iteration, compute every component from the old iterate and the current matrix row; then replace the entire vector.
- Why it is correct: The fixed point of the Jacobi update satisfies `A*x=rhs` when the diagonal is nonzero. For the built tridiagonal matrix, the iteration converges for finite positive n.
- Code: `solution.py`

## 4. Look Back

- Stress test passed?
- Time / space complexity: With dense Python lists, matrix storage is O(n²) and each iteration is O(n²), even though this particular matrix is tridiagonal.
- Re-solve dates: +1 week / +1 month / +3 months

## Verified behavior and limits

- `poisson_matrix(n)` builds the n-by-n tridiagonal matrix with diagonal 2 and adjacent diagonals -1. `jacobi` solves a caller-supplied square system by a fixed number of iterations; it does not stop based on residual tolerance and does not implement conjugate gradient.
- `residual` returns the Euclidean norm of `A*x-rhs`. Matrix/vector size mismatches, zero Jacobi diagonal entries, negative iteration counts, and nonpositive grid sizes are rejected. The matrix has not been scaled by a grid-spacing factor; callers must apply any physical discretization scaling consistently to the right-hand side.
- Focused tests verify a three-variable solution by residual and invalid dimensions/settings (`pytest physics/1d-poisson-implicit/test_solution.py`).
