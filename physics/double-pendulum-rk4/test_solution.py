import math

import pytest

from test_support import load_module

solution = load_module("double_pendulum_solution", r"physics\double-pendulum-rk4\solution.py")


def test_resting_downward_equilibrium_is_fixed_by_rk4() -> None:
    state = (0.0, 0.0, 0.0, 0.0)

    assert solution.equations(state) == (0.0, 0.0, 0.0, 0.0)
    assert solution.rk4_step(state, 0.1) == state


def test_rk4_step_reverses_for_a_small_step() -> None:
    state = (0.2, -0.1, 0.05, 0.03)
    advanced = solution.rk4_step(state, 1e-4)
    returned = solution.rk4_step(advanced, -1e-4)

    assert max(abs(a - b) for a, b in zip(state, returned)) < 1e-10


def test_equations_preserve_the_analytic_energy_derivative() -> None:
    for state in ((0.2, -0.1, 0.05, 0.03), (0.7, -0.4, 1.2, -0.8), (1.0, 0.5, 2.0, 1.0)):
        theta1, theta2, omega1, omega2 = state
        _, _, alpha1, alpha2 = solution.equations(state)
        delta = theta1 - theta2
        energy_rate = (
            (2 * 9.81 * math.sin(theta1) - omega1 * omega2 * math.sin(delta)) * omega1
            + (9.81 * math.sin(theta2) + omega1 * omega2 * math.sin(delta)) * omega2
            + (2 * omega1 + omega2 * math.cos(delta)) * alpha1
            + (omega2 + omega1 * math.cos(delta)) * alpha2
        )

        assert energy_rate == pytest.approx(0.0, abs=1e-12)


def test_rk4_energy_error_decreases_with_step_size() -> None:
    initial = (0.6, -0.3, 0.1, 0.0)
    initial_energy = solution.mechanical_energy(initial)

    def maximum_energy_error(dt: float) -> float:
        state = initial
        max_error = 0.0
        for _ in range(round(0.5 / dt)):
            state = solution.rk4_step(state, dt)
            max_error = max(max_error, abs(solution.mechanical_energy(state) - initial_energy))
        return max_error

    coarse_error = maximum_energy_error(0.02)
    fine_error = maximum_energy_error(0.01)

    assert coarse_error > 0
    assert fine_error < coarse_error / 10
