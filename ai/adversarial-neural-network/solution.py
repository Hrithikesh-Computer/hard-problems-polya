def fgsm(image: list[float], gradient: list[float], epsilon: float) -> list[float]:
    return [
        max(0.0, min(1.0, pixel + epsilon * (1.0 if derivative >= 0 else -1.0)))
        for pixel, derivative in zip(image, gradient)
    ]


def pgd(image: list[float], loss_gradient, epsilon: float, alpha: float, steps: int) -> list[float]:
    adversarial = image[:]
    for _ in range(steps):
        gradient = loss_gradient(adversarial)
        adversarial = fgsm(adversarial, gradient, alpha)
        adversarial = [
            max(0.0, min(1.0, min(pixel, original + epsilon))) for pixel, original in zip(adversarial, image)
        ]
        adversarial = [max(original - epsilon, pixel) for pixel, original in zip(adversarial, image)]
    return adversarial
