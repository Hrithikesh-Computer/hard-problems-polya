def root_count(edges: list[list[int]], guesses: list[list[int]], k: int) -> int:
    """Count roots whose number of matching directed guesses is at least k."""
    n = len(edges) + 1
    graph = [[] for _ in range(n)]
    guessed = {tuple(edge) for edge in guesses}

    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    parent = [-1] * n
    parent[0] = 0
    order = [0]
    for u in order:
        for v in graph[u]:
            if parent[v] == -1:
                parent[v] = u
                order.append(v)

    count = [0] * n
    for v in range(1, n):
        u = parent[v]
        if (u, v) in guessed:
            count[0] += 1

    def reroot(v: int, p: int) -> None:
        for u in graph[v]:
            if u == p:
                continue
            count[u] = count[v]
            if (v, u) in guessed:
                count[u] -= 1
            if (u, v) in guessed:
                count[u] += 1
            reroot(u, v)

    reroot(0, -1)
    return sum(value >= k for value in count)
