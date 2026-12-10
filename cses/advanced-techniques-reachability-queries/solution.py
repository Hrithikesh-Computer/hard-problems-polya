def reachability_queries(n: int, edges: list[tuple[int, int]], queries: list[tuple[int, int]]) -> list[bool]:
    """Answer one-based CSES reachability queries using SCC condensation."""
    if isinstance(n, bool) or not isinstance(n, int) or n <= 0:
        raise ValueError("n must be a positive integer")
    for a, b in [*edges, *queries]:
        if (
            isinstance(a, bool)
            or isinstance(b, bool)
            or not isinstance(a, int)
            or not isinstance(b, int)
            or not 1 <= a <= n
            or not 1 <= b <= n
        ):
            raise ValueError("edge and query vertices must be in [1, n]")

    graph: list[list[int]] = [[] for _ in range(n)]
    reverse: list[list[int]] = [[] for _ in range(n)]
    for a, b in edges:
        graph[a - 1].append(b - 1)
        reverse[b - 1].append(a - 1)

    seen = [False] * n
    order: list[int] = []
    for u in range(n):
        if seen[u]:
            continue
        dfs_stack: list[tuple[int, bool]] = [(u, False)]
        while dfs_stack:
            node, exiting = dfs_stack.pop()
            if exiting:
                order.append(node)
            elif not seen[node]:
                seen[node] = True
                dfs_stack.append((node, True))
                for neighbor in graph[node]:
                    if not seen[neighbor]:
                        dfs_stack.append((neighbor, False))

    component = [-1] * n
    component_count = 0
    for u in reversed(order):
        if component[u] == -1:
            component[u] = component_count
            component_stack = [u]
            while component_stack:
                node = component_stack.pop()
                for neighbor in reverse[node]:
                    if component[neighbor] == -1:
                        component[neighbor] = component_count
                        component_stack.append(neighbor)
            component_count += 1

    dag: list[set[int]] = [set() for _ in range(component_count)]
    for a, b in edges:
        ca, cb = component[a - 1], component[b - 1]
        if ca != cb:
            dag[ca].add(cb)

    reach = [0] * component_count
    for ca in range(component_count):
        reach[ca] |= 1 << ca
    topo: list[int] = []
    indegree = [0] * component_count
    for ca in range(component_count):
        for cb in dag[ca]:
            indegree[cb] += 1
    topo_stack = [u for u, degree in enumerate(indegree) if degree == 0]
    while topo_stack:
        u = topo_stack.pop()
        topo.append(u)
        for v in dag[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                topo_stack.append(v)

    for u in reversed(topo):
        for v in dag[u]:
            reach[u] |= reach[v]

    return [bool(reach[component[a - 1]] & (1 << component[b - 1])) for a, b in queries]
