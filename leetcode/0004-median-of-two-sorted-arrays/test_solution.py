import random

import pytest

from test_support import load_module

solution = load_module(
    "median_solution",
    "leetcode/0004-median-of-two-sorted-arrays/solution.py",
)
brute = load_module(
    "median_brute",
    "leetcode/0004-median-of-two-sorted-arrays/brute.py",
)


@pytest.mark.parametrize(
    ("left", "right", "expected"),
    [
        ([1, 3], [2], 2.0),
        ([1, 2], [3, 4], 2.5),
        ([], [1], 1.0),
        ([2], [], 2.0),
        ([1, 1], [1, 1], 1.0),
        ([10**35], [-(10**35)], 0.0),
        ([10**300], [10**300], float(10**300)),
    ],
)
def test_median_examples(left: list[int], right: list[int], expected: float) -> None:
    assert solution.find_median_sorted_arrays(left, right) == expected


def test_median_matches_merge_reference_on_seeded_sorted_arrays() -> None:
    rng = random.Random(4)
    for _ in range(1000):
        left = sorted(rng.randint(-1000, 1000) for _ in range(rng.randint(0, 20)))
        right = sorted(rng.randint(-1000, 1000) for _ in range(rng.randint(0, 20)))
        if not left and not right:
            right.append(0)

        assert solution.find_median_sorted_arrays(left, right) == brute.find_median_sorted_arrays(left, right)


def test_median_rejects_invalid_contracts() -> None:
    with pytest.raises(ValueError, match="empty arrays"):
        solution.find_median_sorted_arrays([], [])
    with pytest.raises(ValueError, match="sorted"):
        solution.find_median_sorted_arrays([2, 1], [3])
    with pytest.raises(ValueError, match="empty arrays"):
        brute.find_median_sorted_arrays([], [])
    with pytest.raises(ValueError, match="sorted"):
        brute.find_median_sorted_arrays([1, 3], [4, 2])


def test_partition_trace_reports_the_valid_cut_and_direction() -> None:
    trace = solution.trace_median_sorted_arrays([1, 2, 3, 10], [4, 5, 6, 7, 8])

    assert trace[0]["i"] == 2
    assert trace[0]["j"] == 3
    assert trace[0]["valid"] is False
    assert trace[0]["direction"] == "right"
    assert trace[-1]["valid"] is True
    assert trace[-1]["direction"] == "stop"
