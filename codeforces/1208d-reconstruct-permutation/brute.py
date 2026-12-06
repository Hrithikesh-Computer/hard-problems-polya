import itertools


def brute(s: list[int]) -> list[int] | None:
    """Try permutations for random stress tests of small n."""
    n = len(s)
    for p in itertools.permutations(range(1, n + 1)):
        actual = [sum(p[j] for j in range(i + 1, n) if p[j] > p[i]) for i in range(n)]
        if actual == s:
            return list(p)
    return None
