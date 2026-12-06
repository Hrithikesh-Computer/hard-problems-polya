def construct(n: int, d: int) -> list[tuple[int, int]] | None:
    if d > (n - 1) // 2:
        return None

    edges: list[tuple[int, int]] = []
    seen: set[tuple[int, int]] = set()
    for i in range(n):
        for k in range(1, d + 1):
            j = (i + k) % n
            edge = (i, j) if i < j else (j, i)
            if edge not in seen:
                seen.add(edge)
                edges.append((i + 1, j + 1))
    if len(edges) != d * n:
        return None
    return edges


def main() -> None:
    import sys

    n, d = map(int, sys.stdin.buffer.read().split())
    edges = construct(n, d)
    if edges is None:
        print("No")
        return
    print("Yes")
    for u, v in edges:
        print(u, v)


if __name__ == "__main__":
    main()
