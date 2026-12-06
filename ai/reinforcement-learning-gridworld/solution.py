from math import inf


def value_iteration(
    states: list[tuple[int, int]],
    actions: dict[tuple[int, int], list[int]],
    transition,
    rewards,
    discount: float,
    iterations: int = 1000,
    tolerance: float = 1e-10,
) -> dict:
    values = {state: 0.0 for state in states}
    policy = {}

    for _ in range(iterations):
        new_values = {}
        residual = 0.0
        for state in states:
            candidates = []
            for action in actions[state]:
                expected = 0.0
                for next_state, probability in transition(state, action):
                    expected += probability * (rewards(state, action, next_state) + discount * values[next_state])
                candidates.append(expected)
            new_values[state] = max(candidates)
            residual = max(residual, abs(new_values[state] - values[state]))
        values = new_values
        if residual < tolerance:
            break

    for state in states:
        best_action = None
        best_value = -inf
        for action in actions[state]:
            expected = sum(
                probability * (rewards(state, action, next_state) + discount * values[next_state])
                for next_state, probability in transition(state, action)
            )
            if expected > best_value:
                best_value = expected
                best_action = action
        policy[state] = best_action
    return {"values": values, "policy": policy}
