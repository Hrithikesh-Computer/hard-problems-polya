class RollbackDSU:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.size = [1] * n
        self.history: list[tuple[int, int, int]] = []

    def find(self, u: int) -> int:
        while self.parent[u] != u:
            u = self.parent[u]
        return u

    def unite(self, u: int, v: int) -> bool:
        u, v = self.find(u), self.find(v)
        if u == v:
            self.history.append((-1, -1, -1))
            return False
        if self.size[u] < self.size[v]:
            u, v = v, u
        self.history.append((u, v, self.size[u]))
        self.parent[v] = u
        self.size[u] += self.size[v]
        return True

    def rollback(self) -> None:
        u, v, old_size = self.history.pop()
        if u != -1:
            self.parent[v] = v
            self.size[u] = old_size


def dynamic_connectivity(n: int, initial_edges: list[tuple[int, int]], events: list[tuple[int, int, int]]) -> list[int]:
    if isinstance(n, bool) or not isinstance(n, int) or n <= 0:
        raise ValueError("n must be a positive integer")
    if n == 1:
        possible_edges: set[tuple[int, int]] = set()
    else:
        possible_edges = {(u, v) if u < v else (v, u) for u in range(n) for v in range(n) if u != v}

    for edge in [*initial_edges, *((u, v) for _, u, v in events)]:
        u, v = edge
        if (
            isinstance(u, bool)
            or isinstance(v, bool)
            or not isinstance(u, int)
            or not isinstance(v, int)
            or (u, v) not in possible_edges
            and (v, u) not in possible_edges
        ):
            raise ValueError("edge endpoints must be distinct valid vertices")
    for kind, _, _ in events:
        if isinstance(kind, bool) or not isinstance(kind, int) or kind not in {1, 2}:
            raise ValueError("event kind must be 1 or 2")

    k = len(events)
    intervals: dict[tuple[int, int], list[tuple[int, int]]] = {}

    active_since: dict[tuple[int, int], int] = {}
    for edge in initial_edges:
        normalized = edge if edge[0] < edge[1] else (edge[1], edge[0])
        active_since.setdefault(normalized, 0)

    for state in range(1, k + 1):
        kind, u, v = events[state - 1]
        edge = (u, v) if u < v else (v, u)
        if kind == 1:
            active_since.setdefault(edge, state)
        elif edge in active_since:
            left = active_since.pop(edge)
            intervals.setdefault(edge, []).append((left, state))

    for edge, left in active_since.items():
        intervals.setdefault(edge, []).append((left, k + 1))

    segment_size = 1
    while segment_size < k + 1:
        segment_size *= 2
    segments: list[list[tuple[int, int]]] = [[] for _ in range(2 * segment_size)]

    def add(node: int, lo: int, hi: int, left: int, right: int, edge: tuple[int, int]) -> None:
        if right <= lo or hi <= left:
            return
        if left <= lo and hi <= right:
            segments[node].append(edge)
            return
        mid = (lo + hi) // 2
        add(node * 2, lo, mid, left, right, edge)
        add(node * 2 + 1, mid, hi, left, right, edge)

    for edge, edge_intervals in intervals.items():
        for left, right in edge_intervals:
            add(1, 0, segment_size, left, right, edge)

    dsu = RollbackDSU(n)
    answers = [0] * (k + 1)

    def traverse(node: int, lo: int, hi: int) -> None:
        checkpoint = len(dsu.history)
        for u, v in segments[node]:
            dsu.unite(u, v)

        if hi - lo == 1:
            if lo <= k:
                answers[lo] = len({dsu.find(i) for i in range(n)})
        else:
            mid = (lo + hi) // 2
            traverse(node * 2, lo, mid)
            traverse(node * 2 + 1, mid, hi)

        while len(dsu.history) > checkpoint:
            dsu.rollback()

    traverse(1, 0, segment_size)
    return answers


def main() -> None:
    import sys

    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n, m, k = data[:3]
    pos = 3
    initial_edges: list[tuple[int, int]] = []
    for _ in range(m):
        u, v = data[pos] - 1, data[pos + 1] - 1
        pos += 2
        initial_edges.append((u, v) if u < v else (v, u))

    events: list[tuple[int, int, int]] = []
    for _ in range(k):
        kind, u, v = data[pos], data[pos + 1] - 1, data[pos + 2] - 1
        pos += 3
        events.append((kind, u, v))

    print(*dynamic_connectivity(n, initial_edges, events))


if __name__ == "__main__":
    main()
