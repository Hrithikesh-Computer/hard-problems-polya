from test_support import load_module

module = load_module("arc161", "atcoder/arc161-d-equilibrium/solution.py")


def test_arc161_construction() -> None:
    for n in range(1, 31):
        for d in range(1, 15):
            edges = module.construct(n, d)
            possible = d <= (n - 1) // 2
            assert (edges is not None) == possible, (n, d, edges)
            if edges is not None:
                assert len(edges) == d * n
                assert len(set(edges)) == len(edges)
                assert all(1 <= u <= n and 1 <= v <= n and u != v for u, v in edges)
