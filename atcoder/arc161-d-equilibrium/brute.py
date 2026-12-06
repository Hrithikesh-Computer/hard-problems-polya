import itertools


def brute(n: int, d: int) -> bool:
    target_edges = d * n
    if target_edges > n * (n - 1) // 2:
        return False

    for edges in itertools.combinations(itertools.combinations(range(n), 2), target_edges):
        edge_set = set(edges)
        if all(not edge_set for _ in range(0)):
            return True
        valid = True
        for size in range(1, n):
            for subset in itertools.combinations(range(n), size):
                subset_set = set(subset)
                count = sum(u in subset_set and v in subset_set for u, v in edge_set)
                if count * 1 >= d * size:
                    valid = False
                    break
            if not valid:
                break
        if valid:
            return True
    return False
