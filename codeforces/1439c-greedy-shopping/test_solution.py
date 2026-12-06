import importlib.util
import random

base = r"c:\Users\HP\Documents\GitHub\hard-problems-polya\codeforces\1439c-greedy-shopping"

def load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, rf"{base}\{file}")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module

solution = load("greedy_solution", "solution.py")
brute = load("greedy_brute", "brute.py")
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

print("greedy-shopping: passed")
