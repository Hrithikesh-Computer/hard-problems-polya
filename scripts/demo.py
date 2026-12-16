import random


def main() -> int:
    """Print a small deterministic offline demonstration."""
    random.seed(0)
    values = [random.randint(1, 100) for _ in range(10)]
    print("mode=offline deterministic")
    print(f"seed=0 values={values}")
    print(f"count={len(values)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
