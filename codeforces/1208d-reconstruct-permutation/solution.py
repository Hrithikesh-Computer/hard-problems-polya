class Fenwick:
    def __init__(self, n: int) -> None:
        self.n = n
        self.total = [0] * (n + 1)

    def add(self, index: int, value: int) -> None:
        i = index + 1
        while i <= self.n:
            self.total[i] += value
            i += i & -i

    def prefix_sum(self, end: int) -> int:
        total = 0
        i = end
        while i:
            total += self.total[i]
            i -= i & -i
        return total

    def lower_bound(self, target: int) -> int:
        index = 0
        step = 1 << (self.n.bit_length() - 1) if self.n else 0
        while step:
            candidate = index + step
            if candidate <= self.n and self.total[candidate] < target:
                target -= self.total[candidate]
                index = candidate
            step >>= 1
        return index


def restore_permutation(s: list[int]) -> list[int]:
    n = len(s)
    if any(isinstance(value, bool) or not isinstance(value, int) or value < 0 for value in s):
        raise ValueError("array does not describe a permutation")

    available = Fenwick(n)
    remaining_sum = n * (n + 1) // 2
    for value in range(1, n + 1):
        available.add(value - 1, value)

    result = [0] * n

    for i in range(n):
        if s[i] > remaining_sum:
            raise ValueError("array does not describe a permutation")

        prefix_target = remaining_sum - s[i]
        if prefix_target <= 0:
            raise ValueError("array does not describe a permutation")
        index = available.lower_bound(prefix_target)
        if index >= n or available.prefix_sum(index + 1) != prefix_target:
            raise ValueError("array does not describe a permutation")
        chosen = index + 1

        result[i] = chosen
        available.add(chosen - 1, -chosen)
        remaining_sum -= chosen

    if remaining_sum != 0:
        raise ValueError("array does not describe a permutation")
    return result
