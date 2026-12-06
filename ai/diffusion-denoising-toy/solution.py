import math
import random


def forward_noise(sample: float, noise_level: float, randomizer: random.Random) -> float:
    return sample + noise_level * randomizer.gauss(0.0, 1.0)


def reverse_step(noisy_sample: float, noise_level: float, estimated_noise: float) -> float:
    if noise_level <= 0:
        return noisy_sample
    return noisy_sample - estimated_noise * noise_level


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
