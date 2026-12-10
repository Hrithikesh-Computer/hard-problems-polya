import math
import random


def discriminator_score(real_score: float, generated_score: float) -> float:
    """Toy hinge-like discriminator objective; positive favors separation."""
    return min(real_score, 1.0) - max(generated_score, 0.0)


def generator_attempt(noise: float, parameters: tuple[float, float]) -> float:
    scale, shift = parameters
    return scale * noise + shift


def _sigmoid(value: float) -> float:
    if value >= 0:
        return 1.0 / (1.0 + math.exp(-min(value, 60.0)))
    exponential = math.exp(max(value, -60.0))
    return exponential / (1.0 + exponential)


def train_toy_gan(
    real_samples: list[float],
    steps: int = 500,
    learning_rate: float = 0.01,
    batch_size: int = 16,
    seed: int = 0,
) -> dict:
    """Train a scalar affine generator against a logistic scalar discriminator.

    This deliberately tiny GAN can learn location changes but cannot represent
    multimodal distributions or arbitrary image structure.
    """
    if not real_samples:
        raise ValueError("real_samples must not be empty")
    if steps <= 0 or batch_size <= 0 or learning_rate <= 0:
        raise ValueError("steps, batch_size, and learning_rate must be positive")
    rng = random.Random(seed)
    generator_scale, generator_shift = 1.0, 0.0
    discriminator_weight, discriminator_bias = rng.uniform(-0.1, 0.1), 0.0
    discriminator_losses = []
    generator_losses = []

    for _ in range(steps):
        noise = [rng.gauss(0.0, 1.0) for _ in range(batch_size)]
        fakes = [generator_attempt(value, (generator_scale, generator_shift)) for value in noise]
        real_batch = [rng.choice(real_samples) for _ in range(batch_size)]
        weight_gradient = 0.0
        bias_gradient = 0.0
        discriminator_loss = 0.0

        for value, label in [(value, 1.0) for value in real_batch] + [(value, 0.0) for value in fakes]:
            probability = _sigmoid(discriminator_weight * value + discriminator_bias)
            error = probability - label
            weight_gradient += error * value / (2 * batch_size)
            bias_gradient += error / (2 * batch_size)
            clipped_probability = min(max(probability, 1e-12), 1.0 - 1e-12)
            discriminator_loss -= (
                label * math.log(clipped_probability) + (1.0 - label) * math.log(1.0 - clipped_probability)
            ) / (2 * batch_size)
        discriminator_weight -= learning_rate * weight_gradient
        discriminator_bias -= learning_rate * bias_gradient
        discriminator_losses.append(discriminator_loss)

        scale_gradient = 0.0
        shift_gradient = 0.0
        generator_loss = 0.0
        for value, latent in zip(fakes, noise):
            probability = _sigmoid(discriminator_weight * value + discriminator_bias)
            clipped_probability = max(probability, 1e-12)
            generator_loss -= math.log(clipped_probability) / batch_size
            sample_gradient = discriminator_weight * (probability - 1.0) / batch_size
            scale_gradient += sample_gradient * latent
            shift_gradient += sample_gradient
        generator_scale -= learning_rate * scale_gradient
        generator_shift -= learning_rate * shift_gradient
        generator_losses.append(generator_loss)

    return {
        "generator_parameters": (generator_scale, generator_shift),
        "discriminator_parameters": (discriminator_weight, discriminator_bias),
        "discriminator_losses": discriminator_losses,
        "generator_losses": generator_losses,
    }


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
