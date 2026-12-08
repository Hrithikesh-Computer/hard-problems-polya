# Lorenz System and Chaos

- Platform / link: Own mini-project
- Difficulty (site rating): Nonlinear numerical dynamics
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Study deterministic chaos in a three-dimensional nonlinear system.

## Use-Case Story

A researcher runs two simulations of the same chaotic system with nearly identical starting states. They track how quickly the trajectories separate to study sensitivity to initial conditions and estimate a Lyapunov exponent.

## Problem Statement

- **Inputs / data:** sigma, rho, beta, initial state, time horizon.
- **Required result / objective:** Sensitive trajectories and Lyapunov divergence for the Lorenz system.
- **Constraints / evaluation criteria:** Integrate accurately and compare perturbed trajectories.

## 1. Understand

- Unknown: Sensitive trajectories and Lyapunov divergence for the Lorenz system.
- Given / data: sigma, rho, beta, initial state, time horizon.
- Condition / constraints: Integrate accurately and compare perturbed trajectories.
- In my own words: Study deterministic chaos in a three-dimensional nonlinear system.
- Small example worked by hand:
- Edge cases: rho below/at threshold, fixed points, identical initial conditions.

## 2. Plan

- Simplest special case: Linearized fixed point or x=y=z=0 equilibrium.
- Brute force: Fixed-step small-dt RK4 reference.
- Key insight:

## 2b. Geometry / Physics Setup

- Coordinate system: State coordinates (x,y,z); no physical units unless assigned.
- Model: Autonomous Lorenz ODE with constant parameters.
- Degenerate cases: rho <= 1 and rho = 28 critical comparisons.
- Floating point: Use 1e-12 step convergence checks for short horizons.
- Checks: Fixed-point residual, symmetry (x,y) -> (-x,-y), phase-space symmetry, divergence of nearby starts.

## 3. Carry Out

- Algorithm steps:
- Why it is correct:
- Code: `solution.py`; brute force: `brute.py`

## 4. Look Back

- Stress test passed?
- Time / space complexity:
- Alternative solutions:
- Re-solve dates: +1 week / +1 month / +3 months
