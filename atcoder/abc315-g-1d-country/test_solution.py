import importlib.util
import random

base = r"c:\Users\HP\Documents\GitHub\hard-problems-polya\atcoder\abc315-g-1d-country"

def load(name, file):
    spec = importlib.util.spec_from_file_location(name, rf"{base}\{file}")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module

s = load('atcoder_solution', 'solution.py')

randomizer = random.Random(7)
for n in range(1, 8):
    for _ in range(500):
        a = randomizer.randint(1, 12)
        b = randomizer.randint(1, 12)
        c = randomizer.randint(1, 12)
        x = randomizer.randint(1, 250)
        expected = sum(a*i+b*j+c*k == x for i in range(1,n+1) for j in range(1,n+1) for k in range(1,n+1))
        actual = s.solve(n,a,b,c,x)
        assert actual == expected, (n,a,b,c,x,actual,expected)
print('abc315-g: passed')
