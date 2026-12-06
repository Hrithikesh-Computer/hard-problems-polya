import sys


class SegmentTree:
    def __init__(self, values: list[int]) -> None:
        self.n = len(values)
        self.minimum = [0] * (4 * self.n)
        self.maximum = [0] * (4 * self.n)
        self.total = [0] * (4 * self.n)
        self.lazy = [-1] * (4 * self.n)
        if self.n:
            self._build(values, 1, 0, self.n - 1)

    def _build(self, values: list[int], node: int, lo: int, hi: int) -> None:
        if lo == hi:
            self.minimum[node] = self.maximum[node] = self.total[node] = values[lo]
            return

        mid = (lo + hi) // 2
        self._build(values, 2 * node, lo, mid)
        self._build(values, 2 * node + 1, mid + 1, hi)
        self._pull(node)

    def _pull(self, node: int) -> None:
        left = 2 * node
        right = left + 1
        self.minimum[node] = min(self.minimum[left], self.minimum[right])
        self.maximum[node] = max(self.maximum[left], self.maximum[right])
        self.total[node] = self.total[left] + self.total[right]

    def _apply(self, node: int, lo: int, hi: int, value: int) -> None:
        length = hi - lo + 1
        self.minimum[node] = value
        self.maximum[node] = value
        self.total[node] = length * value
        self.lazy[node] = value

    def _push(self, node: int, lo: int, hi: int) -> None:
        if self.lazy[node] == -1 or lo == hi:
            return

        mid = (lo + hi) // 2
        value = self.lazy[node]
        self._apply(2 * node, lo, mid, value)
        self._apply(2 * node + 1, mid + 1, hi, value)
        self.lazy[node] = -1

    def range_chmin(self, left: int, right: int, value: int) -> None:
        if left > right:
            return
        self._range_chmin(1, 0, self.n - 1, left, right, value)

    def _range_chmin(
        self,
        node: int,
        lo: int,
        hi: int,
        left: int,
        right: int,
        value: int,
    ) -> None:
        if right < lo or hi < left or value >= self.maximum[node]:
            return

        if left <= lo and hi <= right and value <= self.minimum[node]:
            self._apply(node, lo, hi, value)
            return

        self._push(node, lo, hi)
        mid = (lo + hi) // 2
        self._range_chmin(2 * node, lo, mid, left, right, value)
        self._range_chmin(2 * node + 1, mid + 1, hi, left, right, value)
        self._pull(node)

    def buy(self, left: int, money: int) -> int:
        if self.n == 0:
            return 0
        count, _ = self._buy(1, 0, self.n - 1, left, money)
        return count

    def _buy(self, node: int, lo: int, hi: int, left: int, money: int) -> tuple[int, int]:
        if hi < left or money < self.minimum[node]:
            return 0, money

        self._push(node, lo, hi)

        if lo >= left and self.total[node] <= money:
            count = hi - lo + 1
            return count, money - self.total[node]

        if lo == hi:
            if money >= self.minimum[node]:
                return 1, money - self.minimum[node]
            return 0, money

        mid = (lo + hi) // 2
        left_count, money = self._buy(2 * node, lo, mid, left, money)
        right_count, money = self._buy(2 * node + 1, mid + 1, hi, left, money)
        return left_count + right_count, money


def solve(prices: list[int], operations: list[list[int]]) -> list[int]:
    tree = SegmentTree(prices)
    answers: list[int] = []

    for operation in operations:
        kind = operation[0]
        if kind == 1:
            _, left, right, value = operation
            tree.range_chmin(left - 1, right - 1, value)
        else:
            _, left, money = operation
            answers.append(tree.buy(left - 1, money))

    return answers


def main() -> None:
    input = sys.stdin.buffer.readline
    first = input().split()
    if not first:
        return

    n, q = map(int, first)
    prices = list(map(int, input().split()))
    operations = [list(map(int, input().split())) for _ in range(q)]

    answers = solve(prices, operations)
    sys.stdout.write("\n".join(map(str, answers)))


if __name__ == "__main__":
    main()
