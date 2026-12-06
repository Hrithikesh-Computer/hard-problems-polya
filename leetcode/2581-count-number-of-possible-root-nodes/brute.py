def root_count_brute(edges: list[list[int]], guesses: list[list[int]], k: int) -> int:
    n = len(edges) + 1
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    guessed = {tuple(edge) for edge in guesses}

    result = 0
    for root in range(n):
        parent = [-1] * n
        parent[root] = root
        stack = [root]
        matches = 0
        while stack:
            u = stack.pop()
            for v in graph[u]:
                if parent[v] != -1:
                    continue
                parent[v] = u
                if (u, v) in guessed:
                    matches += 1
                stack.append(v)
        result += matches >= k
    return result
