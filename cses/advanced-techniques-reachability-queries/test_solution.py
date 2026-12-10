import random

import pytest

from test_support import load_module

solution = load_module(
    "cses_reachability_solution",
    "cses/advanced-techniques-reachability-queries/solution.py",
)
brute = load_module(
    "cses_reachability_brute",
    "cses/advanced-techniques-reachability-queries/brute.py",
)


def test_reachability_handles_cycles_self_queries_and_disconnected_nodes() -> None:
    edges = [(1, 2), (2, 3), (3, 1), (3, 4), (5, 5)]
    queries = [(1, 4), (4, 1), (2, 3), (5, 5), (1, 5)]

    assert solution.reachability_queries(5, edges, queries) == [
        True,
        False,
        True,
        True,
        False,
    ]


def test_reachability_matches_brute_on_seeded_graphs() -> None:
    rng = random.Random(2143)
    for n in range(1, 10):
        for _ in range(40):
            edges = [(a, b) for a in range(1, n + 1) for b in range(1, n + 1) if rng.random() < 0.18]
            queries = [(rng.randint(1, n), rng.randint(1, n)) for _ in range(20)]

            assert solution.reachability_queries(n, edges, queries) == brute.brute(n, edges, queries)


def test_reachability_uses_iterative_dfs_for_long_chains() -> None:
    n = 2500
    edges = [(node, node + 1) for node in range(1, n)]

    assert solution.reachability_queries(
        n,
        edges,
        [(1, n), (n, 1), (n, n)],
    ) == [True, False, True]


@pytest.mark.parametrize(
    ("n", "edges", "queries"),
    [
        (0, [], []),
        (2, [(0, 1)], []),
        (2, [], [(1, 3)]),
    ],
)
def test_reachability_rejects_invalid_vertices(
    n: int, edges: list[tuple[int, int]], queries: list[tuple[int, int]]
) -> None:
    with pytest.raises(ValueError):
        solution.reachability_queries(n, edges, queries)
