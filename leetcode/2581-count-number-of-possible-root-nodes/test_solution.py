import pytest

from test_support import load_module, randomized

solution = load_module("root_count_solution", "leetcode/2581-count-number-of-possible-root-nodes/solution.py")
brute = load_module("root_count_brute", "leetcode/2581-count-number-of-possible-root-nodes/brute.py")


def test_root_count_edge_cases() -> None:
    assert solution.root_count([], [], 0) == 1
    assert solution.root_count([[0, 1], [1, 2]], [[0, 1], [1, 2]], 2) == 1
    assert solution.root_count([[0, 1], [1, 2]], [], 1) == 0


def test_root_count_matches_brute_on_random_trees() -> None:
    rng = randomized(2581)

    for _ in range(500):
        n = rng.randint(1, 10)
        edges = [[node, rng.randrange(node)] for node in range(1, n)]
        guesses = [[u, v] for left, right in edges for u, v in ((left, right), (right, left)) if rng.randrange(2)]
        k = rng.randint(0, n)

        assert solution.root_count(edges, guesses, k) == brute.root_count_brute(edges, guesses, k)


@pytest.mark.parametrize(
    ("edges", "guesses", "k"),
    [
        ([[-1, 0]], [], 0),
        ([[0, 0]], [], 0),
        ([[0, 1], [0, 1]], [], 0),
        ([[0, 1], [1, 2], [0, 2]], [], 0),
        ([[0, 1]], [[0, 3]], 0),
        ([[0, 1]], [], -1),
    ],
)
def test_root_count_rejects_invalid_contract(edges: list[list[int]], guesses: list[list[int]], k: int) -> None:
    with pytest.raises(ValueError):
        solution.root_count(edges, guesses, k)
