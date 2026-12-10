import pytest

from test_support import load_module

solution = load_module(
    "marsh_crossing_solution",
    "project-euler/0607-marsh-crossing/solution.py",
)


def test_equal_speed_crossing_is_a_straight_line() -> None:
    assert solution.crossing_time([2.0, 2.0], [3.0, 4.0], 12.0) == pytest.approx((12.0**2 + 7.0**2) ** 0.5 / 2.0)


def test_zero_tangent_distance_uses_normal_path() -> None:
    assert solution.crossing_time([2.0, 4.0], [3.0, 8.0], 0.0) == pytest.approx(3.5)


def test_project_euler_607_answer() -> None:
    assert solution.project_euler_answer() == pytest.approx(13.1265108586, abs=5e-10)


@pytest.mark.parametrize(
    ("speeds", "widths", "tangent_distance"),
    [
        ([], [], 1.0),
        ([1.0], [], 1.0),
        ([0.0], [1.0], 1.0),
        ([1.0], [-1.0], 1.0),
    ],
)
def test_crossing_rejects_invalid_geometry(speeds: list[float], widths: list[float], tangent_distance: float) -> None:
    with pytest.raises(ValueError):
        solution.crossing_time(speeds, widths, tangent_distance)


def test_marsh_answer_matches_dense_two_strip_reference() -> None:
    brute = load_module(
        "marsh_crossing_brute",
        "project-euler/0607-marsh-crossing/brute.py",
    )
    speeds = [2.0, 4.0]
    widths = [3.0, 5.0]
    tangent_distance = 8.0

    exact = solution.crossing_time(speeds, widths, tangent_distance)
    grid = brute.dense_objective(speeds, widths, tangent_distance)

    assert exact == pytest.approx(grid, abs=0.02)
