from test_support import load_module

solution = load_module("double_pendulum_solution", r"physics\double-pendulum-verlet\solution.py")


def test_resting_downward_equilibrium_is_fixed_by_rk4() -> None:
    state = (0.0, 0.0, 0.0, 0.0)

    assert solution.equations(state) == (0.0, 0.0, 0.0, 0.0)
    assert solution.rk4_step(state, 0.1) == state


def test_rk4_step_reverses_for_a_small_step() -> None:
    state = (0.2, -0.1, 0.05, 0.03)
    advanced = solution.rk4_step(state, 1e-4)
    returned = solution.rk4_step(advanced, -1e-4)

    assert max(abs(a - b) for a, b in zip(state, returned)) < 1e-10
