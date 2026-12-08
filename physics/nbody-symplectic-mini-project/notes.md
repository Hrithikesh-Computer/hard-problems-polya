# N-Body Symplectic Mini-Project

- Platform / link: Own out-of-box numerical physics project
- Difficulty: Advanced numerical dynamics

## Introduction

The task is: Orbital trajectories and long-run energy error.

## Use-Case Story

An astronomy student predicts how several bodies move under mutual gravity over many orbits. They compare integrators not only by short-term position error but also by whether energy and momentum behave plausibly over long runs.

## Problem Statement

- **Inputs / data:** Gravitating point masses, positions, velocities, G, and time horizon.
- **Required result / objective:** Orbital trajectories and long-run energy error.
- **Constraints / evaluation criteria:** Relevant model or validation rule: 2D, Newtonian gravity, no collisions initially. Confirm exact source limits and evaluation criteria before implementation.

## Understand

- Unknown: Orbital trajectories and long-run energy error.
- Given: Gravitating point masses, positions, velocities, G, and time horizon.
- Assumptions: 2D, Newtonian gravity, no collisions initially.
- Edge cases: Close encounters, coincident positions, zero mass, unstable steps.

## Plan

- Simplest case: Two-body circular orbit.
- Brute reference: Very small-step RK4 / high precision integration.
- Key insight: Velocity Verlet is symplectic, so it limits secular energy drift even if short-term position error remains.

## Carry Out

- State and units:
- Steps:
- Proof and conservation checks:
- Code: `solution.py`; brute: `reference.py`

## Look Back

- Halve dt and compare.
- Check momentum, angular momentum, and energy behavior.
