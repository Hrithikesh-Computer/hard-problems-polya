# Double Pendulum RK4 Step

- Platform / link: Own mini-project
- Difficulty (site rating): Numerical dynamics
- Date started: 2026-12-06 | Date solved: 2026-12-11 | Total time: not recorded
- Hint ladder level reached (0–4):

## Introduction

Compute one fourth-order Runge-Kutta step of a simplified double-pendulum model.

## Use-Case Story

A student uses a fixed-size state transition to explore the angular equations for a two-link pendulum with equal unit masses and lengths.

## Problem Statement

- **Inputs / data:** Two angles and two angular velocities.
- **Required result / objective:** One updated four-component state.
- **Constraints / evaluation criteria:** The model uses equal unit masses and lengths, with fixed gravity.

## Visualized

For state `(theta1, theta2, omega1, omega2) = (0, 0, 0, 0)`, both rods hang
vertically at rest. The implemented equations give zero angular accelerations,
so all four RK4 stage derivatives are zero and one step of any valid size
returns the same state. This is the equilibrium check, not a claim about
long-term energy conservation for moving states.

## 1. Understand

- **Unknown:** The updated angles and angular velocities.
- **Given / data:** The current state and a time step.
- **Condition / constraints:** The model uses equal unit masses and lengths.
- **In my own words:** Apply one explicit RK4 step to the angular equations.
- **Small example worked by hand:** Small-angle single-pendulum limiting case.
- **Edge cases:** Zero initial motion and vertical-angle states; masses and lengths are fixed by the equations rather than supplied as inputs.

## 2. Plan

- **Seen this or part of it before?**
- **Related problem I already solved:**
- **Simpler version I can solve first:** One pendulum, single-angle equations.
- **Reference check:** Use equilibrium and forward/backward step checks.
- **Ideas tried that FAILED (and why):**
- **Key insight:** Classical RK4 combines four derivative evaluations to produce a fourth-order one-step update.

## 2b. Geometry / Physics Setup

- **Coordinate system, units, sign conventions:** y positive upward or explicit; angles measured from downward vertical.
- **Model and assumptions:** Point masses, massless rigid rods, no friction or driving, planar motion.
- **Degenerate cases:** Coincident endpoints, zero length, zero mass.
- **Integer or floating point?** Floating point; use eps in 1e-10 range for validation only.
- **Limiting / special cases:** Small-angle pendulum; equal and rigid limiting models.
- **Checks:** The all-zero equilibrium, analytic energy derivative, forward/backward step, and RK4 energy-error convergence under step refinement are tested.

## 3. Carry Out

- **Algorithm steps:** Evaluate the four classical RK4 stages with the double-pendulum angular derivative, then combine them with weights 1, 2, 2, 1.
- **Why it is correct (invariant / proof sketch):** RK4 is a fourth-order explicit Runge-Kutta method for smooth ODEs; this implementation returns a single state update and does not establish long-time conservation.
- **Code:** `solution.py`

## 4. Look Back

- **Stress test passed?** Focused equilibrium, reversibility, energy-derivative, and time-step convergence checks are in `test_solution.py`.
- **Time / space complexity:** O(1) work and O(1) additional space per step for this fixed-size state.
- **Alternative solutions:** A smaller time step or an implicit method can be considered for other accuracy or stability needs, but neither is implemented.
- **Key insight in ONE sentence:** One RK4 call advances the hard-coded equal-mass, equal-length model by one time step.
- **What blocked me:**
- **Where else can this idea be used?** (link `patterns/ode-integration.md`)
- **Re-solve dates:** +1 week / +1 month / +3 months

## Verified behavior and limits

- `equations` and `rk4_step` implement the standard planar double-pendulum angular equations only for equal unit point masses, equal unit rod lengths, and the supplied gravity constant (default 9.81). Angles are measured from the downward vertical; the all-zero state is a fixed point.
- The code contains one classical RK4 step, not a velocity-Verlet implementation or trajectory driver. `mechanical_energy` reports energy for the equal-unit-mass/equal-unit-length model. RK4 does not conserve energy exactly over long runs.
- Focused tests check the resting equilibrium, a small forward/backward step round trip, analytic energy-rate conservation, and decreasing RK4 energy error (`pytest physics/double-pendulum-rk4/test_solution.py`).
