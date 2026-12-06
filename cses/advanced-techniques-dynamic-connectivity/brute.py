def brute(n: int, initial_edges: list[tuple[int, int]], events: list[tuple[int, int, int]]) -> list[int]:
    edges = set(initial_edges)

    def components() -> int:
        parent = list(range(n))

        def find(u: int) -> int:
            while parent[u] != u:
                u = parent[u]
            return u

        for u, v in edges:
            u, v = find(u), find(v)
            if u != v:
                parent[v] = u
        return len({find(i) for i in range(n)})

    answer = [components()]
    for kind, u, v in events:
        edge = (u, v) if u < v else (v, u)
        if kind == 1:
            edges.add(edge)
        else:
            edges.discard(edge)
        answer.append(components())
    return answer
