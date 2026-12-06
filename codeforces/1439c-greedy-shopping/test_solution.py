import random

from test_support import load_module

solution = load_module("greedy_solution", "codeforces/1439c-greedy-shopping/solution.py")
brute = load_module("greedy_brute", "codeforces/1439c-greedy-shopping/brute.py")


def test_greedy_shopping_differential() -> None:
    randomizer = random.Random(23)

    for n in range(1, 20):
        for _ in range(200):
            prices = [randomizer.randint(1, 20) for _ in range(n)]
            operations = []
            for _ in range(30):
                if randomizer.choice([True, False]):
                    left = randomizer.randint(1, n)
                    right = randomizer.randint(left, n)
                    value = randomizer.randint(1, 20)
                    operations.append([1, left, right, value])
                else:
                    left = randomizer.randint(1, n)
                    money = randomizer.randint(0, 100)
                    operations.append([2, left, money])

            assert solution.solve(prices, operations) == brute.brute(prices, operations)


def test_greedy_shopping_edge_cases() -> None:
    assert solution.solve([], []) == []
    assert solution.solve([5, 5, 5], [[2, 1, 0], [2, 1, 15]]) == [0, 3]
    assert solution.solve([10, 9, 8], [[1, 1, 3, 7], [2, 1, 30]]) == [3]
    assert solution.solve([4, 3, 2], [[1, 1, 2, 1], [2, 2, 4]]) == [2]
