from test_support import load_module

module = load_module("rl_gridworld", "ai/reinforcement-learning-gridworld/solution.py")


def transition(state, action):
    return [((1, 1), 1.0)]


def rewards(state, action, next_state):
    return 1.0 if next_state == (1, 1) else 0.0


def test_gridworld_value_iteration() -> None:
    states = [(0, 0), (0, 1), (1, 1)]
    actions = {(0, 0): [0], (0, 1): [0], (1, 1): []}
    result = module.value_iteration(states, actions, transition, rewards, 0.9)

    assert set(result["policy"]) == set(states)
    assert result["policy"][(1, 1)] is None
    assert result["values"][(1, 1)] == 0.0
    assert result["values"][(0, 0)] == 1.0


def test_q_learning_updates_terminal_reward() -> None:
    states = [(0, 0), (1, 1)]
    actions = {(0, 0): [0, 1], (1, 1): []}
    result = module.q_learning(
        states,
        actions,
        lambda state, action: [((1, 1), 1.0)],
        lambda state, action, next_state: float(action == 1),
        (0, 0),
        episodes=100,
        epsilon=1.0,
    )

    assert result["q_values"][((0, 0), 0)] == 0.0
    assert result["q_values"][((0, 0), 1)] > 0.0
    assert result["policy"][(0, 0)] == 1


def test_value_iteration_selects_higher_reward_action() -> None:
    states = [(0, 0), (1, 1)]
    result = module.value_iteration(
        states,
        {(0, 0): [0, 1], (1, 1): []},
        lambda state, action: [((1, 1), 1.0)],
        lambda state, action, next_state: float(action == 1),
        0.9,
    )
    assert result["policy"][(0, 0)] == 1
    assert result["values"][(0, 0)] == 1.0


def test_value_iteration_rejects_invalid_probability_distribution() -> None:
    try:
        module.value_iteration(
            [(0, 0)],
            {(0, 0): [0]},
            lambda state, action: [((0, 0), 0.5)],
            lambda state, action, next_state: 0.0,
            0.9,
        )
    except ValueError as error:
        assert "sum to 1" in str(error)
    else:
        raise AssertionError("invalid transition distribution was accepted")
