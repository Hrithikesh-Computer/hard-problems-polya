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
- Proof and conservation checks: Pair-force contributions are equal and opposite in force; weighted acceleration therefore sums to zero. Long-run energy behavior is not measured by the implementation.
- Code: `solution.py`; brute: `reference.py`

## Look Back

- A one-step reference comparison can use the RK4 helper; focused tests check pair-force balance and isolated drift.
- The code does not provide an energy or angular-momentum diagnostic.

## Verified behavior and limits

- The implementation is a two-dimensional Newtonian pairwise force with Plummer-style softening `r² + epsilon²`, followed by an in-place velocity-Verlet step. Pair interactions are accumulated symmetrically; gravitational constant multiplies the acceleration in the integrator.
- It checks one 2D position and velocity per mass, rejects negative masses/softening, and rejects coincident particles when softening is zero. Positive softening changes the force law; collisions are not modeled as events. The direct pair loop costs O(n²) per acceleration evaluation.
- Focused tests verify weighted pair-force balance, an isolated body's drift, and shape errors (`pytest physics/nbody-symplectic-mini-project/test_solution.py`). No long-run energy benchmark is claimed.
