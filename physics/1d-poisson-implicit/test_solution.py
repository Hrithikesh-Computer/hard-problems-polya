import pytest

from test_support import load_module

solution = load_module("poisson_solution", r"physics\1d-poisson-implicit\solution.py")


def test_jacobi_solves_small_system_and_residual_is_small() -> None:
    matrix = solution.poisson_matrix(3)
    expected = [1.0, 2.0, 3.0]
    rhs = [sum(row[j] * expected[j] for j in range(3)) for row in matrix]

    result = solution.jacobi(matrix, rhs, [0.0, 0.0, 0.0], 300)

    assert result == pytest.approx(expected, abs=1e-10)
    assert solution.residual(matrix, rhs, result) < 1e-10


def test_invalid_dimensions_iterations_and_grid_size_are_rejected() -> None:
    with pytest.raises(ValueError):
        solution.poisson_matrix(0)
    with pytest.raises(ValueError):
        solution.jacobi([[1.0]], [1.0], [0.0], -1)
    with pytest.raises(ValueError):
        solution.jacobi([[0.0]], [1.0], [0.0], 1)
    with pytest.raises(ValueError):
        solution.residual([[1.0, 0.0]], [1.0], [0.0])
