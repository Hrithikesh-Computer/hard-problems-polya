# PID Pendulum Control

- Platform / link: Own out-of-box control theory project
- Difficulty: Advanced simulation/control

## Introduction

The task is: PID gains that stabilize an inverted pendulum around theta=0.

## Use-Case Story

An engineer is tuning a cart-mounted pendulum that should remain upright despite disturbances. The actuator has a force limit, so the controller must stabilize the angle without demanding impossible inputs.

## Problem Statement

- **Inputs / data:** Cart position, pendulum angle, angular velocity, actuator force limit.
- **Required result / objective:** PID gains that stabilize an inverted pendulum around theta=0.
- **Constraints / evaluation criteria:** Relevant model or validation rule: Planar rigid bodies, friction and motor saturation included. Confirm exact source limits and evaluation criteria before implementation.

## Understand

- Unknown: PID gains that stabilize an inverted pendulum around theta=0.
- Given: Cart position, pendulum angle, angular velocity, actuator force limit.
- Assumptions: Planar rigid bodies, friction and motor saturation included.
- Edge cases: Pendulum downward/upward, actuator saturation, noisy angle sensing.

## Plan

- Simplest case: Linearized pendulum without cart dynamics.
- Brute force: Grid/random search over gains plus short simulations.
- Key insight: Proportional-integral-derivative feedback changes damping and steady-state error, but poorly tuned gains can excite the unstable mode.
