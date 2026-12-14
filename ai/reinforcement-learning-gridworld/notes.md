# Tabular Reinforcement Learning: Stochastic Gridworld

## Introduction

This exercise implements planning and model-based Q-learning for small,
finite Markov decision processes without external data or dependencies.

## Use-Case Story

An agent moves through a small stochastic grid, choosing actions to reach a
goal while accounting for transition probabilities and rewards.

## Problem Statement

- **Inputs / data:** Finite states, available actions, transition probabilities, and rewards.
- **Required result / objective:** State values and an optimal policy, or a learned tabular policy.
- **Constraints / evaluation criteria:** Discounted return, valid transition distributions, and explicit terminal states.

This dependency-free exercise implements planning and model-based Q-learning for
small, finite Markov decision processes. It does not load a benchmark or claim
real-world performance.

## Visualized

In the two-state model below, action `0` from `(0, 0)` reaches terminal `(0, 1)`
with probability `1` and reward `1`. With discount `0.9` and terminal value
`0`, one Bellman backup gives
`Q((0,0),0) = 1 + 0.9 * 0 = 1`, so the state value is `1` and the policy picks
that action. A longer nonterminal path would include discounted future value.

## Model contract

- `states` is a non-empty list of unique hashable states (examples use `(row, column)`).
- `actions[state]` lists the available integer actions. An empty list marks a terminal state.
- `transition(state, action)` returns `(next_state, probability)` outcomes whose probabilities
  are non-negative and sum to one. Outcomes must stay within `states`.
- `rewards(state, action, next_state)` returns the transition reward.
- Discount factors must be in `[0, 1)`. Values are initialized to zero.

## Algorithms

`value_iteration(...)` applies synchronous Bellman optimality backups until the
maximum value change reaches `tolerance` or `iterations` is exhausted. It returns
`{"values": state_to_value, "policy": state_to_action}`; terminal policy entries
are `None`. Ties use the first action in the supplied list.

`q_learning(...)` samples from the same transition model, uses epsilon-greedy
action selection, and returns Q-values, a greedy policy, and episode returns.
Its `seed` makes sampling reproducible. It is model-based in the sense that it
requires an explicit transition function, but updates only sampled outcomes.

```python
from solution import value_iteration

states = [(0, 0), (0, 1)]
actions = {(0, 0): [0, 1], (0, 1): []}
transition = lambda state, action: [((0, 1), 1.0)]
reward = lambda state, action, nxt: float(nxt == (0, 1))
result = value_iteration(states, actions, transition, reward, discount=0.9)
print(result["policy"][(0, 0)])
```

Run focused tests from the repository root with
`pytest ai/reinforcement-learning-gridworld/test_solution.py`.

## Scope and limitations

This is tabular planning, not deep reinforcement learning. The state and action
spaces must be enumerable, transitions stationary, and rewards supplied by the
caller. Value iteration assumes a discounted problem; there is no guarantee of
convergence in a fixed iteration budget beyond the reported approximation.
