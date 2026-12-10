import random

from test_support import load_module

module = load_module("diffusion_denoising", "ai/diffusion-denoising-toy/solution.py")


def test_gaussian_denoiser_shrinks_toward_prior_mean() -> None:
    estimate = module.gaussian_denoise(10.0, noise_std=3.0, data_mean=2.0, data_std=1.0)
    assert 2.0 < estimate < 10.0
    assert module.gaussian_denoise(10.0, 0.0, 2.0, 1.0) == 10.0


def test_exact_reverse_chain_has_target_mean_and_variance() -> None:
    rng = random.Random(12)
    samples = [module.sample_reverse_gaussian(3.0, 1.5, [0.2, 0.8, 1.0], rng) for _ in range(2500)]
    mean, std = module.gaussian_parameters(samples)
    assert abs(mean - 3.0) < 0.12
    assert abs(std - 1.5) < 0.12


def test_noise_schedule_and_denoising_errors() -> None:
    assert module.linear_noise_schedule(1) == [0.001]
    assert module.denoising_error([1.0, 2.0], [1.0, 1.0]) == 0.5
    try:
        module.gaussian_denoise(1.0, -1.0, 0.0, 1.0)
    except ValueError:
        pass
    else:
        raise AssertionError("negative noise standard deviation was accepted")
