import importlib.util
import random

base = r"c:\Users\HP\Documents\GitHub\hard-problems-polya\cses\advanced-techniques-dynamic-connectivity"

def load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, rf"{base}\{file}")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module

solution = load("dynamic_solution", "solution.py")
brute = load("dynamic_brute", "brute.py")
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

print("dynamic-connectivity: passed")
