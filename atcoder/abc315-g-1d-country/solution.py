import math


def count_congruence(lo: int, hi: int, residue: int, modulus: int) -> int:
    if lo > hi:
        return 0
    if modulus == 1:
        return hi - lo + 1
    residue %= modulus
    lo = lo + ((residue - lo) % modulus)
    if lo > hi:
        return 0
    return (hi - lo) // modulus + 1


def solve(n: int, a: int, b: int, c: int, x: int) -> int:
    values = (n, a, b, c, x)
    if any(isinstance(value, bool) or not isinstance(value, int) or value <= 0 for value in values):
        raise ValueError("n, a, b, c, and x must be positive integers")

    answer = 0

    for i in range(1, n + 1):
        r = x - a * i
        g = math.gcd(b, c)
        if r < b + c or r % g:
            continue

        lo = max(1, (r - c * n + b - 1) // b)
        hi = min(n, (r - c) // b)
        if lo > hi:
            continue

        b_reduced = b // g
        c_reduced = c // g
        r_reduced = r // g
        common = math.gcd(b_reduced, c_reduced)
        if r_reduced % common:
            continue

        modulus = c_reduced
        residue = (r_reduced * pow(b_reduced, -1, modulus)) % modulus
        answer += count_congruence(lo, hi, residue, modulus)

    return answer


def main() -> None:
    import sys

    n, a, b, c, x = map(int, sys.stdin.buffer.read().split())
    print(solve(n, a, b, c, x))


if __name__ == "__main__":
    main()
