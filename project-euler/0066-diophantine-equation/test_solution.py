import math

import pytest

from test_support import load_module

solution = load_module(
    "pell_solution",
    "project-euler/0066-diophantine-equation/solution.py",
)
brute = load_module(
    "pell_brute",
    "project-euler/0066-diophantine-equation/brute.py",
)


def test_minimal_pell_solutions_satisfy_equation() -> None:
    assert solution.minimal_pell_x(2) == 3
    assert solution.minimal_pell_x(3) == 2
    assert solution.minimal_pell_x(13) == 649
    for d in range(2, 101):
        x = solution.minimal_pell_x(d)
        if math.isqrt(d) ** 2 != d:
            assert x > 0


def test_pell_solver_matches_small_brute_force_ranges() -> None:
    for limit in range(2, 13):
        best_d, best_x = solution.answer(limit)
        assert (best_d, best_x) == brute.brute(limit)


def test_project_euler_66_answer() -> None:
    assert solution.answer() == (661, solution.minimal_pell_x(661))


@pytest.mark.parametrize("d", [0, -1, True, 2.5])
def test_minimal_pell_rejects_invalid_d(d: object) -> None:
    with pytest.raises(ValueError):
        solution.minimal_pell_x(d)  # type: ignore[arg-type]
