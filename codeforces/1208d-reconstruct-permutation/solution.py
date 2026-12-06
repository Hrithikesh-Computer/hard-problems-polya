class Fenwick:
    def __init__(self, n: int) -> None:
        self.n = n
        self.total = [0] * (n + 1)

    def add(self, index: int, value: int) -> None:
        i = index + 1
        while i <= self.n:
            self.total[i] += value
            i += i & -i

    def remove(self, index: int, value: int) -> None:
        i = index + 1
        while i <= self.n:
            self.total[i] -= value
            i += i & -i

    def lower_bound(self, target: int) -> int:
        index = 0
        step = 1 << (self.n.bit_length())
        while step:
            nxt = index + step
            if nxt <= self.n and self.total[nxt] < target:
                target -= self.total[nxt]
                index = nxt
            step >>= 1
        return index


def restore_permutation(s: list[int]) -> list[int]:
    n = len(s)
    available = set(range(1, n + 1))
    result = [0] * n

    remaining = set(available)
    for i in range(n):
        chosen = None
        for value in sorted(available):
            greater_sum = sum(right for right in available - {value} if right > value)
            if greater_sum == s[i]:
                chosen = value
                break
        if chosen is None:
            raise ValueError("array does not describe a permutation")
        result[i] = chosen
        available.remove(chosen)
    return result
