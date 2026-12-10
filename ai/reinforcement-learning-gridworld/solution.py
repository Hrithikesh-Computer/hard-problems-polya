"""Tabular planning and learning helpers for small stochastic MDPs."""

import random

State = tuple[int, int]
Transition = tuple[State, float]


def _validate_model(
    states: list[State],
    actions: dict[State, list[int]],
    transition,
    discount: float,
) -> None:
    if not states or len(set(states)) != len(states):
        raise ValueError("states must be a non-empty list of unique states")
    if not 0 <= discount < 1:
        raise ValueError("discount must be in [0, 1)")
    state_set = set(states)
    for state in states:
        for action in actions.get(state, []):
            outcomes = list(transition(state, action))
            if not outcomes:
                raise ValueError(f"action {action!r} in state {state!r} has no outcomes")
            total = 0.0
            for next_state, probability in outcomes:
                if next_state not in state_set:
                    raise ValueError(f"transition reaches unknown state {next_state!r}")
                if probability < 0:
                    raise ValueError("transition probabilities must be non-negative")
                total += probability
            if abs(total - 1.0) > 1e-9:
                raise ValueError("transition probabilities for each state/action must sum to 1")


def value_iteration(
    states: list[State],
    actions: dict[State, list[int]],
    transition,
    rewards,
    discount: float,
    iterations: int = 1000,
    tolerance: float = 1e-10,
) -> dict:
    """Return optimal state values and a greedy policy; states without actions are terminal."""
    _validate_model(states, actions, transition, discount)
    if iterations <= 0 or tolerance < 0:
        raise ValueError("iterations must be positive and tolerance non-negative")

    values = {state: 0.0 for state in states}
    for _ in range(iterations):
        new_values = {}
        residual = 0.0
        for state in states:
            candidates = [
                sum(
                    probability * (rewards(state, action, next_state) + discount * values[next_state])
                    for next_state, probability in transition(state, action)
                )
                for action in actions.get(state, [])
            ]
            new_values[state] = max(candidates) if candidates else 0.0
            residual = max(residual, abs(new_values[state] - values[state]))
        values = new_values
        if residual <= tolerance:
            break

    policy = {}
    for state in states:
        candidates = [
            (
                sum(
                    probability * (rewards(state, action, next_state) + discount * values[next_state])
                    for next_state, probability in transition(state, action)
                ),
                action,
            )
            for action in actions.get(state, [])
        ]
        policy[state] = max(candidates, key=lambda candidate: candidate[0])[1] if candidates else None
    return {"values": values, "policy": policy}


def q_learning(
    states: list[State],
    actions: dict[State, list[int]],
    transition,
    rewards,
    start_state: State,
    episodes: int = 500,
    max_steps: int = 100,
    discount: float = 0.9,
    learning_rate: float = 0.1,
    epsilon: float = 0.1,
    seed: int = 0,
) -> dict:
    """Learn a tabular policy by sampling transitions; empty action lists are terminal states."""
    _validate_model(states, actions, transition, discount)
    if start_state not in states:
        raise ValueError("start_state must be in states")
    if episodes <= 0 or max_steps <= 0:
        raise ValueError("episodes and max_steps must be positive")
    if not 0 < learning_rate <= 1 or not 0 <= epsilon <= 1:
        raise ValueError("learning_rate must be in (0, 1] and epsilon in [0, 1]")

    rng = random.Random(seed)
    q_values = {(state, action): 0.0 for state in states for action in actions.get(state, [])}
    returns = []
    for _ in range(episodes):
        state = start_state
        episode_return = 0.0
        for _ in range(max_steps):
            available = actions.get(state, [])
            if not available:
                break
            if rng.random() < epsilon:
                action = rng.choice(available)
            else:
                action = max(available, key=lambda candidate: q_values[(state, candidate)])
            outcomes = list(transition(state, action))
            next_state = rng.choices(
                [outcome[0] for outcome in outcomes], weights=[outcome[1] for outcome in outcomes], k=1
            )[0]
            reward = rewards(state, action, next_state)
            next_actions = actions.get(next_state, [])
            bootstrap = max((q_values[(next_state, candidate)] for candidate in next_actions), default=0.0)
            key = (state, action)
            q_values[key] += learning_rate * (reward + discount * bootstrap - q_values[key])
            episode_return += reward
            state = next_state
            if not next_actions:
                break
        returns.append(episode_return)

    policy = {
        state: max(actions[state], key=lambda action: q_values[(state, action)]) if actions.get(state) else None
        for state in states
    }
    return {"q_values": q_values, "policy": policy, "episode_returns": returns}
