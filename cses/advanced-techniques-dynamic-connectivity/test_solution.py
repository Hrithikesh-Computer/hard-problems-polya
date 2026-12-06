import random

from test_support import load_module

solution = load_module("dynamic_solution", "cses/advanced-techniques-dynamic-connectivity/solution.py")
brute = load_module("dynamic_brute", "cses/advanced-techniques-dynamic-connectivity/brute.py")


def test_dynamic_connectivity_randomized() -> None:
    randomizer = random.Random(31)

    for n in range(2, 9):
        possible = [(u, v) for u in range(n) for v in range(u + 1, n)]
        for _ in range(300):
            initial = set(randomizer.sample(possible, randomizer.randrange(min(len(possible), n) + 1)))
            active = set(initial)
            events = []
            for _ in range(randomizer.randint(1, 15)):
                u, v = randomizer.choice(possible)
                edge = (u, v)
                if edge in active:
                    kind = 2
                    active.remove(edge)
                else:
                    kind = 1
                    active.add(edge)
                events.append((kind, u, v))

            actual = solution.dynamic_connectivity(n, list(initial), events)
            expected = brute.brute(n, list(initial), events)
            assert actual == expected, (n, initial, events, actual, expected)
