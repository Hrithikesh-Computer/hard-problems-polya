import itertools

from test_support import load_module

solution = load_module("restore_solution", "codeforces/1208d-reconstruct-permutation/solution.py")
brute = load_module("restore_brute", "codeforces/1208d-reconstruct-permutation/brute.py")


def test_restore_permutation_exhaustive_small_cases() -> None:
    for n in range(1, 8):
        for permutation in itertools.permutations(range(1, n + 1)):
            suffix_sums = [
                sum(permutation[j] for j in range(i + 1, n) if permutation[j] > permutation[i]) for i in range(n)
            ]
            actual = solution.restore_permutation(suffix_sums)
            assert actual == list(permutation), (permutation, suffix_sums, actual)


def test_restore_permutation_long_position_and_invalid_input() -> None:
    permutation = list(range(1, 301))
    suffix_sums = [
        sum(permutation[j] for j in range(i + 1, 300) if permutation[j] > permutation[i]) for i in range(300)
    ]
    assert solution.restore_permutation(suffix_sums) == permutation

    try:
        solution.restore_permutation([999])
    except ValueError:
        pass
    else:
        raise AssertionError("invalid suffix array must be rejected")
