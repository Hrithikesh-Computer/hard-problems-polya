import math
import random


def forward_noise(sample: float, noise_level: float, randomizer: random.Random) -> float:
    return sample + noise_level * randomizer.gauss(0.0, 1.0)


def reverse_step(noisy_sample: float, noise_level: float, estimated_noise: float) -> float:
    if noise_level <= 0:
        return noisy_sample
    return noisy_sample - estimated_noise * noise_level


def gaussian_denoise(noisy_sample: float, noise_std: float, data_mean: float, data_std: float) -> float:
    """Return the exact posterior mean for a Gaussian prior plus Gaussian noise."""
    if noise_std < 0 or data_std < 0:
        raise ValueError("standard deviations must be non-negative")
    data_variance = data_std**2
    noise_variance = noise_std**2
    total_variance = data_variance + noise_variance
    if total_variance == 0:
        return data_mean
    return data_mean + data_variance / total_variance * (noisy_sample - data_mean)


def sample_reverse_gaussian(
    data_mean: float,
    data_std: float,
    noise_schedule: list[float],
    randomizer: random.Random,
) -> float:
    """Sample an exact reverse chain when the 1D Gaussian data prior is known.

    The schedule contains additive Gaussian standard deviations. This is an
    analytic reference process, not a learned diffusion model.
    """
    if data_std < 0 or any(level < 0 for level in noise_schedule):
        raise ValueError("standard deviations must be non-negative")
    data_variance = data_std**2
    cumulative_noise_variance = sum(level**2 for level in noise_schedule)
    sample = data_mean + math.sqrt(data_variance + cumulative_noise_variance) * randomizer.gauss(0.0, 1.0)
    remaining_noise_variance = cumulative_noise_variance

    for level in reversed(noise_schedule):
        level_variance = level**2
        prior_variance = data_variance + remaining_noise_variance - level_variance
        total_variance = prior_variance + level_variance
        if total_variance:
            posterior_mean = data_mean + prior_variance / total_variance * (sample - data_mean)
            posterior_variance = prior_variance * level_variance / total_variance
            sample = posterior_mean + math.sqrt(posterior_variance) * randomizer.gauss(0.0, 1.0)
        remaining_noise_variance -= level_variance
    return sample


def gaussian_parameters(samples: list[float]) -> tuple[float, float]:
    if not samples:
        raise ValueError("samples must not be empty")
    mean = sum(samples) / len(samples)
    variance = sum((value - mean) ** 2 for value in samples) / len(samples)
    return mean, math.sqrt(variance)


def linear_noise_schedule(steps: int, start: float = 0.001, end: float = 0.1) -> list[float]:
    if steps <= 0:
        return []
    if steps == 1:
        return [start]
    return [start + (end - start) * i / (steps - 1) for i in range(steps)]


def denoising_error(targets: list[float], estimates: list[float]) -> float:
    if len(targets) != len(estimates):
        raise ValueError("target and estimate lengths must match")
    if not targets:
        return 0.0
    return sum((target - estimate) ** 2 for target, estimate in zip(targets, estimates)) / len(targets)
