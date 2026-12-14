# Lorenz System and Chaos

- Platform / link: Own mini-project
- Difficulty (site rating): Nonlinear numerical dynamics
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Evaluate the Lorenz vector field and advance the state by one RK4 step.

## Use-Case Story

A learner checks the Lorenz equations at equilibrium and advances a state with a chosen parameter set and time step.

## Problem Statement

- **Inputs / data:** sigma, rho, beta, current state, and time step.
- **Required result / objective:** The derivative at a state and one updated state.
- **Constraints / evaluation criteria:** The caller supplies parameters and time step; this module does not choose accuracy tolerances.

## Visualized

At the origin `(x, y, z) = (0, 0, 0)`, the Lorenz derivatives are
`sigma*(0-0) = 0`, `0*(rho-0)-0 = 0`, and `0*0-beta*0 = 0`.
Thus the vector field is zero there, and an RK4 step leaves the state at the
origin for any supplied parameters and step size.

## 1. Understand

- Unknown: The vector field and one-step RK4 result.
- Given / data: sigma, rho, beta, current state, and time step.
- Condition / constraints: The caller supplies parameters and time step.
- In my own words: Evaluate the autonomous Lorenz system and a single RK4 update.
- Small example worked by hand:
- Edge cases: Equilibrium at the origin and parameter choices that change the vector field.

## 2. Plan

- Simplest special case: Linearized fixed point or x=y=z=0 equilibrium.
- Reference check: The origin equilibrium and the system's sign symmetry.
- Key insight: RK4 evaluates the vector field at four points within the step and combines those derivatives.

## 2b. Geometry / Physics Setup

- Coordinate system: State coordinates (x,y,z); no physical units unless assigned.
- Model: Autonomous Lorenz ODE with constant parameters.
- Degenerate cases: The origin is a fixed point regardless of parameter values; this module does not identify bifurcations.
- Floating point: State and parameters use Python floating-point values; callers choose their time-step policy.
- Checks: The fixed point and `(x,y) -> (-x,-y)` vector-field symmetry are tested; nearby-trajectory divergence is not computed.

## 3. Carry Out

- Algorithm steps: Evaluate `k1` at the current state, `k2` and `k3` at half steps, and `k4` at a full step, then combine the derivatives with RK4 weights.
- Why it is correct: The RK4 tableau defines a fourth-order local integration rule for a smooth ODE; this code applies it once.
- Code: `solution.py`

## 4. Look Back

- Stress test passed? Equilibrium and symmetry tests are in `test_solution.py`.
- Time / space complexity: O(1) work and O(1) additional space per one-step update.
- Alternative solutions:
- Re-solve dates: +1 week / +1 month / +3 months

## Verified behavior and limits

- The vector field is `dx/dt=sigma*(y-x)`, `dy/dt=x*(rho-z)-y`, `dz/dt=x*y-beta*z`; `rk4_step` advances this autonomous system by one classical fourth-order Runge-Kutta step.
- The origin is an equilibrium for any parameters, and the vector field is invariant under `(x,y,z) -> (-x,-y,z)` with the matching derivative transformation. A single RK4 step does not calculate a Lyapunov exponent or classify chaos; step size and time horizon remain caller choices.
- Focused tests check the origin and the symmetry identity (`pytest physics/lorenz-system-chaos/test_solution.py`).
