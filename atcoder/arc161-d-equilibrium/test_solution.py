import importlib.util

base = r"c:\Users\HP\Documents\GitHub\hard-problems-polya\atcoder\arc161-d-equilibrium"
spec = importlib.util.spec_from_file_location("arc161", rf"{base}\solution.py")
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)

for n in range(1, 31):
    for d in range(1, 15):
        edges = module.construct(n, d)
        possible = d <= (n - 1) // 2
        assert (edges is not None) == possible, (n, d, edges)
        if edges is not None:
            assert len(edges) == d*n
            assert len(set(edges)) == len(edges)
            assert all(1 <= u <= n and 1 <= v <= n and u != v for u, v in edges)
print("arc161-d: passed")
