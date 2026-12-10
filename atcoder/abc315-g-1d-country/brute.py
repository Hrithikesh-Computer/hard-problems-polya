def brute(n: int, a: int, b: int, c: int, x: int) -> int:
    result = 0
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            remainder = x - a * i - b * j
            if remainder >= c and remainder % c == 0:
                k = remainder // c
                if 1 <= k <= n:
                    result += 1
    return result
