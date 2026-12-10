import random

import pytest

from test_support import load_module


def test_mlp_training() -> None:
    mlp = load_module("mlp_training", "ai/mlp-from-scratch-xor/solution.py")
    trained = mlp.train_xor(hidden_size=8, epochs=3000, seed=3)
    assert trained["predictions"] == [0, 1, 1, 0], trained["predictions"]
    assert trained["losses"][0] >= trained["losses"][-1]


def test_generative_and_diffusion_helpers() -> None:
    gan = load_module("gan_toy", "ai/gan-tiny-synthetic-images/solution.py")
    assert gan.distribution_divergence([0.0, 1.0], [0.0, 1.0]) == 0.0
    assert gan.moment_distance([0.0, 1.0], [0.0, 1.0]) == 0.0

    diffusion = load_module("diffusion_toy", "ai/diffusion-denoising-toy/solution.py")
    mean, std = diffusion.gaussian_parameters([1.0, 1.0, 1.0])
    assert mean == 1.0 and std == 0.0
    assert len(diffusion.linear_noise_schedule(5)) == 5

    randomizer = random.Random(1)
    for n in range(1, 50):
        values = [randomizer.random() * 10 for _ in range(n)]
        mean, _ = diffusion.gaussian_parameters(values)
        assert mean >= 0.0


def test_fairness_and_architecture_search() -> None:
    fairness = load_module("fairness", "ai/model-calibration-fairness/solution.py")
    assert abs(fairness.calibration_error([0, 1, 0, 1], [0.1, 0.9, 0.2, 0.8]) - 0.15) < 0.2

    demo = fairness.demographic_parity([0, 1, 0, 1], [0, 1, 1, 1], [0, 0, 1, 1])
    assert set(demo) == {0, 1}

    nas = load_module("nas", "ai/neural-architecture-search/solution.py")
    models = [{"accuracy": 0.9, "cost": 10}, {"accuracy": 0.8, "cost": 5}, {"accuracy": 0.7, "cost": 8}]
    assert len(nas.pareto_frontier(models)) == 2


def test_calibration_rejects_invalid_probability_inputs() -> None:
    fairness = load_module("fairness_validation", "ai/model-calibration-fairness/solution.py")
    with pytest.raises(ValueError):
        fairness.calibration_error([0, 1], [0.2, 1.2])
    with pytest.raises(ValueError):
        fairness.calibration_error([0, 2], [0.2, 0.8])
