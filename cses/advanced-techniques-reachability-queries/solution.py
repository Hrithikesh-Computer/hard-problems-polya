def reachability_queries(n: int, edges: list[tuple[int, int]], queries: list[tuple[int, int]]) -> list[bool]:
    graph = [[] for _ in range(n)]
    reverse = [[] for _ in range(n)]
    for a, b in edges:
        graph[a].append(b)
        reverse[b].append(a)

    seen = [False] * n
    order: list[int] = []

    def dfs(u: int) -> None:
        seen[u] = True
        for v in graph[u]:
            if not seen[v]:
                dfs(v)
        order.append(u)

    for u in range(n):
        if not seen[u]:
            dfs(u)

    component = [-1] * n
    component_count = 0

    def assign(u: int) -> None:
        component[u] = component_count
        for v in reverse[u]:
            if component[v] == -1:
                assign(v)

    for u in reversed(order):
        if component[u] == -1:
            assign(u)
            component_count += 1

    dag = [set() for _ in range(component_count)]
    for a, b in edges:
        ca, cb = component[a], component[b]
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
    stack = [u for u, degree in enumerate(indegree) if degree == 0]
    while stack:
        u = stack.pop()
        topo.append(u)
        for v in dag[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                stack.append(v)

    for u in reversed(topo):
        for v in dag[u]:
            reach[u] |= reach[v]

    return [bool(reach[component[a]] & (1 << component[b])) for a, b in queries]
