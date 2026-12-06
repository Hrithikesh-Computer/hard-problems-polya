import importlib.util
import itertools
import random

base = r"c:\Users\HP\Documents\GitHub\hard-problems-polya\codeforces\1208d-reconstruct-permutation"

def load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, rf"{base}\{file}")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module

solution = load("restore_solution", "solution.py")
brute = load("restore_brute", "brute.py")

randomizer = random.Random(19)
for n in range(1, 8):
    for p in itertools.permutations(range(1, n + 1)):
        s = [sum(p[j] for j in range(i + 1, n) if p[j] > p[i]) for i in range(n)]
        actual = solution.restore_permutation(s)
        assert actual == list(p), (p, s, actual)
print("restore-permutation: passed")
