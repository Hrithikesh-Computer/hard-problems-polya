from scripts.benchmark_sweep import benchmark_seeds


def test_benchmark_seeds_is_seed_sensitive_and_reproducible() -> None:
    def objective(seed: int) -> float:
        return seed * 0.1

    first = benchmark_seeds(objective, [0, 1, 2])
    second = benchmark_seeds(objective, [0, 1, 2])

    assert first == second
    assert abs(first["mean"] - 0.1) < 1e-12
