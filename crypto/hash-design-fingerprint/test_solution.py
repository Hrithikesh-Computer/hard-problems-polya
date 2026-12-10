from math import exp

import pytest

from test_support import load_module

solution = load_module("hash_fingerprint_solution", r"crypto\hash-design-fingerprint\solution.py")


def test_collision_estimate_and_repeated_bucket_count() -> None:
    assert solution.collision_probability(0, 8) == 0.0
    assert solution.collision_probability(1, 8) == 0.0
    assert solution.collision_probability(2, 1) == pytest.approx(1 - exp(-1))
    assert solution.count_collisions([1, 5, 1, -3], 4) == 3


def test_invalid_domain_sizes_are_rejected() -> None:
    with pytest.raises(ValueError):
        solution.collision_probability(-1, 8)
    with pytest.raises(ValueError):
        solution.collision_probability(2, 0)
    with pytest.raises(ValueError):
        solution.count_collisions([1], 0)
