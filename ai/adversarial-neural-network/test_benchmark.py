import sys

from test_support import load_module

solution = load_module(
    "adversarial_solution_benchmark_dependency",
    "ai/adversarial-neural-network/solution.py",
)
sys.modules["solution"] = solution
benchmark = load_module(
    "adversarial_benchmark",
    "ai/adversarial-neural-network/benchmark.py",
)


def test_synthetic_adversarial_benchmark_is_reproducible() -> None:
    first = benchmark.benchmark(seed=20261210, epsilon=0.1)
    second = benchmark.benchmark(seed=20261210, epsilon=0.1)

    assert first == second
    assert first["sample_count"] == 500
    assert 0.0 <= first["clean_accuracy"] <= 1.0
    assert 0.0 <= first["fgsm_accuracy"] <= 1.0
    assert 0.0 <= first["pgd_accuracy"] <= 1.0
    assert 0.0 <= first["fgsm_success"] <= 1.0
    assert 0.0 <= first["pgd_success"] <= 1.0
