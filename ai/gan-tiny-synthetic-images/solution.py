def discriminator_score(real_score: float, generated_score: float) -> float:
    """Toy hinge-like discriminator objective; positive favors separation."""
    return min(real_score, 1.0) - max(generated_score, 0.0)


def generator_attempt(noise: float, parameters: tuple[float, float]) -> float:
    scale, shift = parameters
    return scale * noise + shift


def distribution_divergence(real_samples: list[float], generated_samples: list[float], bins: int = 20) -> float:
    if not real_samples or not generated_samples:
        return float("inf")
    if bins <= 0:
        raise ValueError("bins must be positive")
    minimum = min(real_samples + generated_samples)
    maximum = max(real_samples + generated_samples)
    width = (maximum - minimum) / bins if maximum > minimum else 1.0

    def histogram(samples: list[float]) -> list[float]:
        result = [0.0] * bins
        for value in samples:
            index = min(bins - 1, max(0, int((value - minimum) / width)))
            result[index] += 1.0
        total = len(samples)
        return [value / total for value in result]

    real_histogram = histogram(real_samples)
    generated_histogram = histogram(generated_samples)
    return sum(abs(a - b) for a, b in zip(real_histogram, generated_histogram))


def moment_distance(real_samples: list[float], generated_samples: list[float]) -> float:
    if not real_samples or not generated_samples:
        return float("inf")
    real_mean = sum(real_samples) / len(real_samples)
    generated_mean = sum(generated_samples) / len(generated_samples)
    real_variance = sum((value - real_mean) ** 2 for value in real_samples) / len(real_samples)
    generated_variance = sum((value - generated_mean) ** 2 for value in generated_samples) / len(generated_samples)
    return abs(real_mean - generated_mean) + abs(real_variance - generated_variance)
