# Random-Walk Hitting-Time Invariants

- Platform / link: Own out-of-box probability project
- Difficulty: Advanced probability and stochastic processes

## Introduction

The task is: Expected hitting time and probability of absorbing at each boundary.

## Use-Case Story

A particle moves randomly along a line until it reaches one of two absorbing boundaries. An analyst wants both the expected number of steps before it stops and the probability that it exits at each boundary.

## Problem Statement

- **Inputs / data:** 1D state set, transition probabilities, starting state, absorbing boundaries.
- **Required result / objective:** Expected hitting time and probability of absorbing at each boundary.
- **Constraints / evaluation criteria:** Integer boundaries with `left < right`, an inclusive starting state, and a fixed right-step probability in `[0,1]`.

## Visualized

For a fair walk between absorbing states `0` and `3`, starting at `1`, the
probability of hitting `0` first is `(3-1)/3 = 2/3`. The expected time to hit
either boundary is `1*(3-1) = 2` steps. These values include absorption at
either endpoint; starting at an endpoint instead gives time zero.

## Understand

- Unknown: Expected hitting time and probability of absorbing at each boundary.
- Given: 1D state set, transition probabilities, starting state, absorbing boundaries.
- Edge cases: Starting at either absorbing boundary, fair drift, and deterministic right-step probabilities 0 and 1.

## Plan

- Simpler case: Symmetric walk on {0,1,2,3}.
- Brute force: Explicit sparse linear equations for small intervals and Monte Carlo simulation.
- Key insight: First-step recurrences give closed forms for the left-absorption probability and expected absorption time.

## Verified behavior and limits

- For an integer interval `left < right`, the endpoints are absorbing; `p_right` is the one-step probability of moving right from an interior state. The solution returns the probability of absorption at `left` and the expected number of steps to either endpoint.
- Endpoint starts return immediate absorption (time zero). Deterministic probabilities 0 and 1 return the corresponding one-sided distance; invalid intervals, starts, or probabilities are rejected. Near `p_right=0.5`, the formulas use the symmetric-walk limit within `1e-12` to avoid cancellation.
- With `n = right-left`, `s = start-left`, and `r=(1-p_right)/p_right`, the left-absorption probability is `(r**s-1)/(r**n-1)` when `r != 1`; the expected time uses the corresponding right-absorption probability in `(s-n*P_right)/(1-2*p_right)`. Exponent-scaled forms avoid overflow for strongly biased walks.
- Focused checks cover the fair formula, deterministic endpoints, and invalid inputs (`pytest probability/random-walk-hitting-times/test_solution.py`). These are analytical formulas, not Monte Carlo estimates.
