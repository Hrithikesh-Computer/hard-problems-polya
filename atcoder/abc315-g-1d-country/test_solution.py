import random

import pytest

from test_support import load_module

solution = load_module("atcoder_solution", "atcoder/abc315-g-1d-country/solution.py")
brute = load_module("atcoder_brute", "atcoder/abc315-g-1d-country/brute.py")


def test_abc315_g_differential() -> None:
    randomizer = random.Random(7)

    for n in range(1, 8):
        for _ in range(500):
            a = randomizer.randint(1, 12)
            b = randomizer.randint(1, 12)
            c = randomizer.randint(1, 12)
            x = randomizer.randint(1, 250)
            expected = sum(
                a * i + b * j + c * k == x for i in range(1, n + 1) for j in range(1, n + 1) for k in range(1, n + 1)
            )
            actual = solution.solve(n, a, b, c, x)
            assert actual == expected, (n, a, b, c, x, actual, expected)
            assert actual == brute.brute(n, a, b, c, x), (n, a, b, c, x, actual)


@pytest.mark.parametrize(
    "args",
    [
        (0, 1, 1, 1, 1),
        (1, 0, 1, 1, 1),
        (1, 1, 0, 1, 1),
        (1, 1, 1, 0, 1),
        (1, 1, 1, 1, 0),
        (True, 1, 1, 1, 1),
    ],
)
def test_solve_rejects_invalid_positive_integer_contract(args: tuple[int, ...]) -> None:
    with pytest.raises(ValueError):
        solution.solve(*args)


def test_solve_handles_large_multipliers_without_overflow() -> None:
    n = 100
    assert solution.solve(n, 10**12, 10**12 + 1, 10**12 + 2, 10**15) == 0
