# Reinforcement Learning Gridworld

- Platform / link: Own AI mini-project
- Difficulty: Advanced AI foundations

## Introduction

The task is: Optimal action policy in a stochastic gridworld.

## Use-Case Story

An agent moves through a small grid where actions may not always work as intended. It receives rewards for reaching a goal and penalties for hazards, and must learn which action to choose from each state.

## Problem Statement

- **Inputs / data:** States, four actions, rewards, terminal states, and transition probabilities.
- **Required result / objective:** Optimal action policy in a stochastic gridworld.
- **Constraints / evaluation criteria:** Choose policy/values without evaluating every candidate action by blind search.

## 1. Understand

- Unknown: Optimal action policy in a stochastic gridworld.
- Given: States, four actions, rewards, terminal states, and transition probabilities.
- Conditions: Choose policy/values without evaluating every candidate action by blind search.
- Small example: 3x3 grid with a single goal and a lava terminal state.
- Edge cases: Ties, blocked cells, no policy with high reward, transitions that leave state unchanged.

## 2. Plan

- Simplest special case: Deterministic gridworld with no discounting.
- Brute force: Enumerate complete policies for tiny grids.
- Key insight: Bellman optimality makes value iteration sufficient even when actions are stochastic.

## 3. Carry Out

- Implement policy/value iteration, Q-learning, epsilon scheduling, replay-free on-policy comparison, and convergence checks.
- Code: `solution.py`; brute force: `brute.py`

## 4. Look Back

- Stress test against policy enumeration.
- Checks: Bellman residual, tie-breaking, convergence, undiscounted limiting behavior.
