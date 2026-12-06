import math
import random


def forward_noise(sample: float, noise_level: float, randomizer: random.Random) -> float:
    return sample + noise_level*randomizer.gauss(0.0, 1.0)


def reverse_step(noisy_sample: float, noise_level: float, estimated_noise: float) -> float:
    if noise_level <= 0:
        return noisy_sample
    return noisy_sample-estimated_noise*noise_level


def gaussian_parameters(samples: list[float]) -> tuple[float, float]:
    mean = sum(samples)/len(samples)
    variance = sum((value-mean)**2 for value in samples)/len(samples)
    return mean, math.sqrt(variance)
