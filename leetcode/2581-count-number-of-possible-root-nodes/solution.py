def root_count(edges: list[list[int]], guesses: list[list[int]], k: int) -> int:
    """Count roots whose number of matching directed guesses is at least k."""
    if isinstance(k, bool) or not isinstance(k, int) or k < 0:
        raise ValueError("k must be a non-negative integer")
    n = len(edges) + 1
    if n == 0:
        raise ValueError("a tree must contain at least one node")
    if len(edges) != n - 1:
        raise ValueError("edges must describe a tree")

    graph = [[] for _ in range(n)]
    seen_edges: set[tuple[int, int]] = set()
    for edge in edges:
        if not isinstance(edge, list) or len(edge) != 2:
            raise ValueError("each edge must contain two endpoints")
        u, v = edge
        if (
            isinstance(u, bool)
            or isinstance(v, bool)
            or not isinstance(u, int)
            or not isinstance(v, int)
            or u == v
            or not 0 <= u < n
            or not 0 <= v < n
        ):
            raise ValueError("edge endpoints must be distinct valid node indices")
        key = (u, v) if u < v else (v, u)
        if key in seen_edges:
            raise ValueError("duplicate edges are not allowed")
        seen_edges.add(key)
        graph[u].append(v)
        graph[v].append(u)

    for u in range(n):
        if len(graph[u]) != len(set(graph[u])):
            raise ValueError("duplicate adjacency is not allowed")

    seen = [False] * n
    seen[0] = True
    stack = [0]
    visited = 0
    while stack:
        u = stack.pop()
        visited += 1
        for v in graph[u]:
            if seen[v]:
                continue
            seen[v] = True
            stack.append(v)
    if visited != n:
        raise ValueError("edges must describe a connected tree")

    for guess in guesses:
        if not isinstance(guess, list) or len(guess) != 2:
            raise ValueError("each guess must contain two endpoints")
        u, v = guess
        if (
            isinstance(u, bool)
            or isinstance(v, bool)
            or not isinstance(u, int)
            or not isinstance(v, int)
            or not 0 <= u < n
            or not 0 <= v < n
            or u == v
        ):
            raise ValueError("guess endpoints must be valid node indices")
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
