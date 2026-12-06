from test_support import load_module

module = load_module("rl_gridworld", "ai/reinforcement-learning-gridworld/solution.py")


def transition(state, action):
    return [((1, 1), 1.0)]


def rewards(state, action, next_state):
    return 1.0 if next_state == (1, 1) else 0.0


def test_gridworld_value_iteration() -> None:
    states = [(0, 0), (0, 1), (1, 1)]
    actions = {state: [0] for state in states}
    result = module.value_iteration(states, actions, transition, rewards, 0.9)

    assert set(result["policy"]) == set(states)
    assert all(result["values"][state] >= 0 for state in states)
