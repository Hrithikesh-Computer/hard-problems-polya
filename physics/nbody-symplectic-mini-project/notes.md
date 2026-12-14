# N-Body Symplectic Mini-Project

- Platform / link: Own out-of-box numerical physics project
- Difficulty: Advanced numerical dynamics

## Introduction

The task is: Advance 2D point masses by one softened-gravity velocity-Verlet step.

## Use-Case Story

A learner advances point masses under softened pairwise gravity and checks action-reaction balance before attempting multi-step orbital simulations.

## Problem Statement

- **Inputs / data:** Masses, 2D positions and velocities, time step, gravitational constant, and softening.
- **Required result / objective:** Update positions and velocities in place by one time step.
- **Constraints / evaluation criteria:** Two-dimensional point masses; softening modifies the force at short distances; collisions are not events.

## Visualized

With one mass at `(0, 0)`, velocity `(1, 0)`, and `dt = 0.5`, there are no
pairwise forces, so acceleration is zero. Velocity Verlet therefore leaves
velocity `(1, 0)` unchanged and drifts the position to `(0.5, 0)`. This isolated
case checks the update convention without invoking softening or collisions.

## Understand

- Unknown: Updated positions and velocities after a single step.
- Given: Masses, 2D positions and velocities, `G`, softening, and `dt`.
- Assumptions: 2D pairwise gravity with fixed softening.
- Edge cases: Close encounters, coincident positions, zero mass, unstable steps.

## Plan

- Simplest case: Two-body circular orbit.
- Brute reference: Very small-step RK4 / high precision integration.
- Key insight: Velocity Verlet applies half velocity updates on either side of the position update.

## Carry Out

- State and units: Positions and velocities are mutable 2D lists; `G`, masses, and `dt` must use consistent units.
- Steps: Compute pairwise accelerations, apply a half velocity update, advance positions, recompute acceleration, and apply the second half velocity update.
- Proof and conservation checks: Pair-force contributions are equal and opposite in force; weighted acceleration therefore sums to zero. The mechanical-energy diagnostic is checked for bounded drift over a fixed-step two-body orbit.
- Code: `solution.py`; brute: `reference.py`

## Look Back

- Focused tests check pair-force balance, isolated drift, input validation, softening, and bounded energy drift on a two-body orbit.
- `mechanical_energy` reports kinetic plus Plummer-softened potential energy; long-run energy is bounded, not exactly constant.

## Verified behavior and limits

- The implementation is a two-dimensional Newtonian pairwise force with Plummer-style softening `r² + epsilon²`, followed by an in-place velocity-Verlet step. Pair interactions are accumulated symmetrically; gravitational constant multiplies the acceleration in the integrator.
- It checks one 2D position and velocity per mass, rejects negative masses/softening, and rejects coincident particles when softening is zero. Positive softening changes the force law; collisions are not modeled as events. The direct pair loop costs O(n²) per acceleration evaluation.
- Focused tests verify weighted pair-force balance, isolated drift, finite/shape validation, softening propagation, and bounded energy drift (`pytest physics/nbody-symplectic-mini-project/test_solution.py`). The energy check is a deterministic small-orbit regression, not a general stability guarantee.
