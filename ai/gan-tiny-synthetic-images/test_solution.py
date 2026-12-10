import math

from test_support import load_module

module = load_module("gan_tiny_synthetic", "ai/gan-tiny-synthetic-images/solution.py")


def test_toy_gan_training_is_repeatable_and_finite() -> None:
    first = module.train_toy_gan([1.0, 2.0, 3.0], steps=20, seed=7)
    second = module.train_toy_gan([1.0, 2.0, 3.0], steps=20, seed=7)

    assert first == second
    assert len(first["generator_losses"]) == 20
    assert all(math.isfinite(value) for value in first["generator_parameters"])
    assert first["generator_parameters"] != (1.0, 0.0)


def test_distribution_metrics_and_invalid_training_data() -> None:
    assert module.distribution_divergence([0.0, 1.0], [0.0, 1.0]) == 0.0
    assert module.moment_distance([0.0, 1.0], [0.0, 1.0]) == 0.0
    try:
        module.train_toy_gan([], steps=2)
    except ValueError:
        pass
    else:
        raise AssertionError("empty real data was accepted")
