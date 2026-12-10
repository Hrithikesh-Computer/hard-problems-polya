import random

from test_support import load_module

median = load_module(
    "median_fuzz",
    "leetcode/0004-median-of-two-sorted-arrays/solution.py",
)


def test_seeded_mixed_length_median_fuzz() -> None:
    rng = random.Random(20261210)
    for _ in range(500):
        left = sorted(rng.randint(-100, 100) for _ in range(rng.randint(0, 30)))
        right = sorted(rng.randint(-100, 100) for _ in range(rng.randint(0, 30)))
        merged = sorted(left + right)
        if not merged:
            right = [0]
            merged = [0]
        expected = (
            float(merged[len(merged) // 2])
            if len(merged) % 2
            else (merged[len(merged) // 2 - 1] + merged[len(merged) // 2]) / 2.0
        )
        assert median.find_median_sorted_arrays(left, right) == expected
