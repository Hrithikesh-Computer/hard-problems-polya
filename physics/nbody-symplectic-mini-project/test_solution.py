import pytest

from test_support import load_module

solution = load_module("nbody_solution", r"physics\nbody-symplectic-mini-project\solution.py")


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
