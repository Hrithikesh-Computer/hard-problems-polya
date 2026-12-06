def brute(n: int, a: int, b: int, c: int, x: int) -> int:
    result = 0
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            remainder = x - a * i - b * j
            if remainder >= c:
                k = remainder // c
                if k <= n:
                    result += k
                elif k > n:
                    result += n
    return result
