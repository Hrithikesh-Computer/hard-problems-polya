# PID Pendulum Control

- Platform / link: Own out-of-box control theory project
- Difficulty: Advanced simulation/control

## Introduction

The task is: Apply a saturated PID controller to a simplified scalar angle model.

## Use-Case Story

A learner checks PID force saturation and the response of a toy scalar angle model. The model is not a cart-mounted or physically complete inverted pendulum.

## Problem Statement

- **Inputs / data:** Initial angle and angular velocity, controller gains, time step, step count, and force limit.
- **Required result / objective:** A list of simulated angle, angular velocity, and clamped force values.
- **Constraints / evaluation criteria:** The implemented model uses acceleration `force - theta`, not cart/pendulum rigid-body dynamics.

## Visualized

Start at `theta = 0`, angular velocity `0`, with any finite controller gains
and positive time step. The error is zero, so the PID output is zero and
clamping leaves the force at zero. The modeled acceleration `force - theta` is
also zero, so the simulated state remains at rest for this step.

## Understand

- Unknown: The simulated sequence of angle, angular velocity, and controller force.
- Given: Initial state, gains, time step, step count, and force limit.
- Assumptions: Scalar toy angular dynamics with a saturated force.
- Edge cases: Zero state, actuator saturation, zero step count; sensing noise and physical pendulum orientations are not modeled.

## Plan

- Simplest case: Zero angle and zero angular velocity.
- Reference check: Verify saturation, startup derivative, and one update.
- Key insight: A controller's force is bounded before it is applied to the simplified state update.

## Verified behavior and limits

- This code is a deliberately simplified scalar model: controller output is clamped to `[-force_limit, force_limit]`, and the simulated acceleration is `force - theta` with unit inertia and stiffness. It omits cart translation, friction, motor dynamics, and sensor noise; it is not a full inverted-pendulum model.
- `simulate_pid` uses a fixed positive time step, explicit integral accumulation, a backward-difference derivative, and semi-implicit Euler state updates. Initial previous error is initialized to the current error to avoid a derivative kick at startup. Negative step counts and force limits are rejected.
- Focused tests verify startup derivative behavior, saturation, and invalid settings (`pytest control/pid-pendulum-mini-project/test_solution.py`); no gain set or stabilization claim is made.
