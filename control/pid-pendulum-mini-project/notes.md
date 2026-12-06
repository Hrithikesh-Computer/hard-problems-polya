# PID Pendulum Control

- Platform / link: Own out-of-box control theory project
- Difficulty: Advanced simulation/control

## Understand

- Unknown: PID gains that stabilize an inverted pendulum around theta=0.
- Given: Cart position, pendulum angle, angular velocity, actuator force limit.
- Assumptions: Planar rigid bodies, friction and motor saturation included.
- Edge cases: Pendulum downward/upward, actuator saturation, noisy angle sensing.

## Plan

- Simplest case: Linearized pendulum without cart dynamics.
- Brute force: Grid/random search over gains plus short simulations.
- Key insight: Proportional-integral-derivative feedback changes damping and steady-state error, but poorly tuned gains can excite the unstable mode.
