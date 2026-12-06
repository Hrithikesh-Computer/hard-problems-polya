import random

from test_support import load_module

solution = load_module(
    "root_solution",
    "leetcode/2581-count-number-of-possible-root-nodes/solution.py",
)
brute = load_module(
    "root_brute",
    "leetcode/2581-count-number-of-possible-root-nodes/brute.py",
)


def test_rerooting_randomized() -> None:
    randomizer = random.Random(1)

    for n in range(2, 9):
        for _ in range(100):
            edges = [[randomizer.randrange(v), v] for v in range(1, n)]
            guesses = []
            for _ in range(randomizer.randrange(n + 1)):
                u = randomizer.randrange(n)
                v = randomizer.randrange(n)
                if u != v:
                    guesses.append([u, v])
            k = randomizer.randrange(n + 1)

            fast = solution.root_count(edges, guesses, k)
            slow = brute.root_count_brute(edges, guesses, k)

            assert fast == slow, (n, edges, guesses, k, fast, slow)
