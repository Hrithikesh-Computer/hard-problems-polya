class SegmentTree:
    def __init__(self, values: list[int]) -> None:
        self.n = len(values)
        self.values = values[:]

    def range_chmin(self, node: int, lo: int, hi: int, left: int, right: int, value: int) -> None:
        for i in range(left, right + 1):
            self.values[i] = min(self.values[i], value)

    def buy(self, node: int, lo: int, hi: int, left: int, money: int) -> tuple[int, int]:
        count = 0
        for i in range(left, self.n):
            if money >= self.values[i]:
                money -= self.values[i]
                count += 1
        return count, money


def solve(prices: list[int], operations: list[list[int]]) -> list[int]:
    tree = SegmentTree(prices)
    answers: list[int] = []
    for operation in operations:
        kind = operation[0]
        if kind == 1:
            _, left, right, value = operation
            tree.range_chmin(1, 0, len(prices) - 1, left - 1, right - 1, value)
        else:
            _, left, money = operation
            count, _ = tree.buy(1, 0, len(prices) - 1, left - 1, money)
            answers.append(count)
    return answers
