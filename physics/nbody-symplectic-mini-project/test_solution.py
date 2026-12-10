from math import sqrt

import pytest

from test_support import load_module

solution = load_module("nbody_solution", r"physics\nbody-symplectic-mini-project\solution.py")
reference = load_module("nbody_rk4_reference", r"physics\nbody-symplectic-mini-project\reference.py")


def test_pair_accelerations_conserve_weighted_momentum() -> None:
    accelerations = solution.accelerations([2.0, 3.0], [[-1.0, 0.0], [1.0, 0.0]])

    assert 2 * accelerations[0][0] + 3 * accelerations[1][0] == pytest.approx(0.0)
    assert accelerations[0][1] == accelerations[1][1] == 0.0


def test_single_body_and_input_shape_validation() -> None:
    positions = [[1.0, 2.0]]
    velocities = [[0.5, -0.5]]
    solution.velocity_verlet([1.0], positions, velocities, 0.1, 1.0)

    assert positions == [[1.05, 1.95]]
    assert velocities == [[0.5, -0.5]]
    with pytest.raises(ValueError):
        solution.accelerations([1.0], [])
    with pytest.raises(ValueError):
        solution.velocity_verlet([1.0], [[0.0, 0.0]], [], 0.1, 1.0)


def test_velocity_verlet_uses_softening_and_bounds_energy_drift() -> None:
    softening = 0.01
    speed = sqrt(0.5 / (1 + softening**2) ** 1.5)
    masses = [1.0, 1.0]
    positions = [[-0.5, 0.0], [0.5, 0.0]]
    velocities = [[0.0, -speed], [0.0, speed]]
    initial_energy = solution.mechanical_energy(masses, positions, velocities, 1.0, softening)
    max_energy_error = 0.0

    for _ in range(1000):
        solution.velocity_verlet(masses, positions, velocities, 0.005, 1.0, softening)
        energy = solution.mechanical_energy(masses, positions, velocities, 1.0, softening)
        max_energy_error = max(max_energy_error, abs(energy - initial_energy))

    assert max_energy_error < 1e-4


def test_acceleration_and_integrator_reject_nonfinite_inputs() -> None:
    with pytest.raises(ValueError):
        solution.accelerations([1.0], [[float("nan"), 0.0]])
    with pytest.raises(ValueError):
        solution.velocity_verlet([1.0], [[0.0, 0.0]], [[0.0, 0.0]], float("inf"), 1.0)


def test_velocity_verlet_agrees_with_small_step_rk4_reference() -> None:
    masses = [1.0, 0.7]
    initial_positions = [[-0.8, 0.1], [0.9, -0.2]]
    initial_velocities = [[0.1, 0.3], [-0.2, -0.1]]
    dt = 1e-4
    positions = [position.copy() for position in initial_positions]
    velocities = [velocity.copy() for velocity in initial_velocities]
    reference_positions = [position.copy() for position in initial_positions]
    reference_velocities = [velocity.copy() for velocity in initial_velocities]

    solution.velocity_verlet(masses, positions, velocities, dt, 0.8)
    reference.rk4_nbody_reference(masses, reference_positions, reference_velocities, dt, 0.8)

    for actual, expected in zip(positions + velocities, reference_positions + reference_velocities):
        assert actual == pytest.approx(expected, abs=1e-10)
