def brute(n: int, edges: list[tuple[int, int]], queries: list[tuple[int, int]]) -> list[bool]:
    graph = [[] for _ in range(n)]
    for a, b in edges:
        graph[a - 1].append(b - 1)

    answers: list[bool] = []
    for a, b in queries:
        a -= 1
        b -= 1
        seen = {a}
        stack = [a]
        while stack:
            u = stack.pop()
            if u == b:
                answers.append(True)
                break
            for v in graph[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        else:
            answers.append(False)
    return answers
