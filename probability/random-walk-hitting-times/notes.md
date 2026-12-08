# Random-Walk Hitting-Time Invariants

- Platform / link: Own out-of-box probability project
- Difficulty: Advanced probability and stochastic processes

## Introduction

The task is: Expected hitting time and probability of absorbing at each boundary.

## Problem Statement

- **Inputs / data:** 1D state set, transition probabilities, starting state, absorbing boundaries.
- **Required result / objective:** Expected hitting time and probability of absorbing at each boundary.
- **Constraints / evaluation criteria:** Exact limits, assumptions, and evaluation criteria are not recorded in this note; verify them against the linked source before implementation.

## Understand

- Unknown: Expected hitting time and probability of absorbing at each boundary.
- Given: 1D state set, transition probabilities, starting state, absorbing boundaries.
- Edge cases: Drift, biased walks, closed intervals, zero transition probability.

## Plan

- Simpler case: Symmetric walk on {0,1,2,3}.
- Brute force: Explicit sparse linear equations for small intervals and Monte Carlo simulation.
- Key insight: Hitting probabilities and times solve linear recurrences or Poisson equations derived by first-step analysis.
