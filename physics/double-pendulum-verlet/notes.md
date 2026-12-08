# Double Pendulum: RK4 vs Velocity Verlet

- Platform / link: Own mini-project
- Difficulty (site rating): Numerical dynamics
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Integrate a double-pendulum model and compare method accuracy.

## Use-Case Story

A physics student simulates a double pendulum for a long time and wants to distinguish real chaotic motion from numerical drift. Comparing RK4 and velocity Verlet reveals how each integrator handles trajectories and energy.

## Problem Statement

- **Inputs / data:** Two point masses, rod lengths, gravity, initial angles and angular velocities.
- **Required result / objective:** Angular trajectories and long-run energy error.
- **Constraints / evaluation criteria:** Use a fixed time step first, then convergence-test it.

## 1. Understand

- **Unknown:** Angular trajectories and long-run energy error.
- **Given / data:** Two point masses, rod lengths, gravity, initial angles and angular velocities.
- **Condition / constraints:** Use a fixed time step first, then convergence-test it.
- **In my own words:** Integrate a double-pendulum model and compare method accuracy.
- **Small example worked by hand:** Small-angle single-pendulum limiting case.
- **Edge cases:** Zero initial motion, equal masses, vertical states, near-equal rods.

## 2. Plan

- **Seen this or part of it before?**
- **Related problem I already solved:**
- **Simpler version I can solve first:** One pendulum, single-angle equations.
- **Brute force + complexity:** Very small step RK4 reference; O(T/dt) per comparison.
- **Ideas tried that FAILED (and why):**
- **Key insight:**

## 2b. Geometry / Physics Setup

- **Coordinate system, units, sign conventions:** y positive upward or explicit; angles measured from downward vertical.
- **Model and assumptions:** Point masses, massless rigid rods, no friction or driving, planar motion.
- **Degenerate cases:** Coincident endpoints, zero length, zero mass.
- **Integer or floating point?** Floating point; use eps in 1e-10 range for validation only.
- **Limiting / special cases:** Small-angle pendulum; equal and rigid limiting models.
- **Checks:** Conservation of energy and angular momentum where applicable; symmetry; halving dt convergence.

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
- **Where else can this idea be used?** (link `patterns/ode-integration.md`)
- **Re-solve dates:** +1 week / +1 month / +3 months
