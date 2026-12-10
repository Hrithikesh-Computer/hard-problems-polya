import pytest

from test_support import load_module

solution = load_module("pid_solution", r"control\pid-pendulum-mini-project\solution.py")


def test_derivative_term_has_no_initial_setpoint_kick() -> None:
    first_step = solution.simulate_pid(0.2, 0.0, 0.01, 1, 0.0, 0.0, 1.0, 100.0)[0]

    assert first_step[2] == 0.0


def test_force_saturation_and_invalid_simulation_settings() -> None:
    assert solution.pid_control(10.0, 0.0, 0.0, 2.0, 0.0, 0.0, 3.0) == 3.0
    assert solution.pid_control(-10.0, 0.0, 0.0, 2.0, 0.0, 0.0, 3.0) == -3.0
    with pytest.raises(ValueError):
        solution.simulate_pid(0.0, 0.0, 0.0, 1, 1.0, 0.0, 0.0, 1.0)
    with pytest.raises(ValueError):
        solution.simulate_pid(0.0, 0.0, 0.1, -1, 1.0, 0.0, 0.0, 1.0)
    with pytest.raises(ValueError):
        solution.pid_control(1.0, 0.0, 0.0, 1.0, 0.0, 0.0, -1.0)
