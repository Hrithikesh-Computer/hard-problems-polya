import tracemalloc

from test_support import load_module

median = load_module(
    "median_performance",
    "leetcode/0004-median-of-two-sorted-arrays/solution.py",
)


def test_large_median_is_bounded() -> None:
    left = list(range(0, 20_000, 2))
    right = list(range(1, 20_000, 2))

    tracemalloc.start()
    result = median.find_median_sorted_arrays(left, right)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    assert result == 9999.5
    assert peak < 8 * 1024 * 1024
