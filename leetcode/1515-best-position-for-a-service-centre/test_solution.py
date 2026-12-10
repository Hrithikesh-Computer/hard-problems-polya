import pytest

from test_support import load_module

solution = load_module(
    "service_centre_solution",
    "leetcode/1515-best-position-for-a-service-centre/solution.py",
)


@pytest.mark.parametrize(
    ("positions", "expected"),
    [
        ([[3, 4]], 0.0),
        ([[0, 0], [2, 0]], 2.0),
        ([[0, 0], [0, 2], [2, 0], [2, 2]], 4.0 * 2.0**0.5),
        ([[0, 0], [2, 0], [1, 3**0.5]], 2.0 * 3.0**0.5),
        ([[0, 0], [0, 0], [10, 0]], 10.0),
    ],
)
def test_geometric_median_known_cases(positions: list[list[int]], expected: float) -> None:
    assert solution.get_min_dist(positions) == pytest.approx(expected, abs=1e-7)


def test_geometric_median_rejects_empty_or_invalid_points() -> None:
    with pytest.raises(ValueError):
        solution.get_min_dist([])
    with pytest.raises(ValueError):
        solution.get_min_dist([[0, 1, 2]])
    with pytest.raises(ValueError):
        solution.get_min_dist([[0, float("inf")]])


def test_geometric_median_matches_small_dense_grid_oracle() -> None:
    brute = load_module(
        "service_centre_brute",
        "leetcode/1515-best-position-for-a-service-centre/brute.py",
    )
    positions = [[0.0, 0.0], [3.0, 0.0], [1.0, 2.0]]

    result = solution.get_min_dist(positions)
    _, _, brute_result = brute.geometric_median_brute(positions)

    assert result == pytest.approx(brute_result, abs=0.25)
