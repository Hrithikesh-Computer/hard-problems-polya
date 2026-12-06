import importlib.util
import random

base = r"c:\Users\HP\Documents\GitHub\hard-problems-polya\leetcode\2581-count-number-of-possible-root-nodes"

def load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, rf"{base}\{filename}")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module

solution = load("root_solution", "solution.py")
brute = load("root_brute", "brute.py")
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

print("reroot randomized: passed")
