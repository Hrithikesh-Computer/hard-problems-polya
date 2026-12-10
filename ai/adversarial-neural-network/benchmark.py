import math
import random

from solution import attack_success_rate, fgsm, pgd


def sigmoid(value: float) -> float:
    clipped = max(-30.0, min(30.0, value))
    return 1.0 / (1.0 + math.exp(-clipped))


def logistic_loss_gradient(point: list[float], weights: list[float], label: int) -> list[float]:
    logit = sum(weight * pixel for weight, pixel in zip(weights, point))
    derivative = sigmoid(logit) - label
    return [derivative * weight for weight in weights]


def synthetic_linear_dataset(seed: int = 20261210, count: int = 500) -> tuple[list[list[float]], list[int]]:
    rng = random.Random(seed)
    features: list[list[float]] = []
    labels: list[int] = []
    for _ in range(count):
        x = [rng.random(), rng.random()]
        label = int(x[0] - x[1] + rng.uniform(-0.15, 0.15) >= 0)
        features.append(x)
        labels.append(label)
    return features, labels


def benchmark(seed: int = 20261210, epsilon: float = 0.1) -> dict[str, float | int]:
    features, labels = synthetic_linear_dataset(seed)
    weights = [1.0, -1.0]
    clean_predictions = [int(sum(weight * pixel for weight, pixel in zip(weights, point)) >= 0) for point in features]

    fgsm_predictions: list[int] = []
    pgd_predictions: list[int] = []
    for point, label in zip(features, labels):
        gradient = logistic_loss_gradient(point, weights, label)
        fgsm_point = fgsm(point, gradient, epsilon)
        pgd_point = pgd(
            point,
            lambda candidate, label=label: logistic_loss_gradient(candidate, weights, label),
            epsilon,
            alpha=0.025,
            steps=8,
        )
        fgsm_predictions.append(int(sum(weight * pixel for weight, pixel in zip(weights, fgsm_point)) >= 0))
        pgd_predictions.append(int(sum(weight * pixel for weight, pixel in zip(weights, pgd_point)) >= 0))

    clean_accuracy = sum(label == prediction for label, prediction in zip(labels, clean_predictions)) / len(labels)
    fgsm_accuracy = sum(label == prediction for label, prediction in zip(labels, fgsm_predictions)) / len(labels)
    pgd_accuracy = sum(label == prediction for label, prediction in zip(labels, pgd_predictions)) / len(labels)

    return {
        "seed": seed,
        "epsilon": epsilon,
        "sample_count": len(labels),
        "clean_accuracy": clean_accuracy,
        "fgsm_accuracy": fgsm_accuracy,
        "pgd_accuracy": pgd_accuracy,
        "fgsm_success": attack_success_rate(labels, clean_predictions, fgsm_predictions),
        "pgd_success": attack_success_rate(labels, clean_predictions, pgd_predictions),
    }


if __name__ == "__main__":
    print(benchmark())
