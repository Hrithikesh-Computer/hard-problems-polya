import sys


def cross(a: tuple[int, int], b: tuple[int, int], c: tuple[int, int]) -> int:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def convex_hull(points: list[tuple[int, int]]) -> list[tuple[int, int]]:
    points = sorted(set(points))
    if len(points) <= 1:
        return points

    def build(seq: list[tuple[int, int]]) -> list[tuple[int, int]]:
        hull: list[tuple[int, int]] = []
        for p in seq:
            while len(hull) >= 2 and cross(hull[-2], hull[-1], p) <= 0:
                hull.pop()
            hull.append(p)
        return hull

    lower = build(points)
    upper = build(list(reversed(points)))
    lower.pop()
    upper.pop()
    return lower + upper


def main() -> None:
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    output: list[str] = []
    while True:
        n = int(next(it))
        if n == 0:
            break
        points = [(int(next(it)), int(next(it))) for _ in range(n)]
        hull = convex_hull(points)
        output.append(str(len(hull)))
        for x, y in hull:
            output.append(f"{x} {y}")
    sys.stdout.write("\n".join(output))


if __name__ == "__main__":
    main()
