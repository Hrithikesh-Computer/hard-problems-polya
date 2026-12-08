import math


def _validate_image_and_gradient(image: list[float], gradient: list[float]) -> None:
    if len(image) != len(gradient):
        raise ValueError("image and gradient must have equal length")
    if not image:
        raise ValueError("image must not be empty")
    if any(not math.isfinite(float(value)) for value in [*image, *gradient]):
        raise ValueError("image and gradient values must be finite")


def _validate_radius(epsilon: float) -> None:
    if not math.isfinite(epsilon) or epsilon < 0:
        raise ValueError("epsilon must be finite and non-negative")


def fgsm(image: list[float], gradient: list[float], epsilon: float) -> list[float]:
    """Return a one-step L-infinity attack clipped to [0, 1]."""
    _validate_image_and_gradient(image, gradient)
    _validate_radius(epsilon)

    attacked = []
    for pixel, derivative in zip(image, gradient):
        if derivative > 0:
            candidate = pixel + epsilon
        elif derivative < 0:
            candidate = pixel - epsilon
        else:
            candidate = pixel
        attacked.append(max(0.0, min(1.0, candidate)))
    return attacked


def pgd(image: list[float], loss_gradient, epsilon: float, alpha: float, steps: int) -> list[float]:
    """Return a projected multi-step L-infinity attack.

    Each step follows the loss gradient and is projected into the intersection
    of the image box [0, 1]^n and the original-image epsilon box.
    """
    if not callable(loss_gradient):
        raise TypeError("loss_gradient must be callable")
    if len(image) == 0:
        raise ValueError("image must not be empty")
    if any(not math.isfinite(float(value)) for value in image):
        raise ValueError("image values must be finite")
    _validate_radius(epsilon)
    _validate_radius(alpha)
    if isinstance(steps, bool) or not isinstance(steps, int) or steps < 0:
        raise ValueError("steps must be a non-negative integer")

    adversarial = image[:]
    for _ in range(steps):
        gradient = loss_gradient(adversarial)
        _validate_image_and_gradient(adversarial, gradient)

        # The per-coordinate step is then projected in two stages:
        # 1. Clip to [0, 1].
        # 2. Clip relative to the original image by epsilon.
        adversarial = fgsm(adversarial, gradient, alpha)
        adversarial = [
            max(original - epsilon, min(original + epsilon, pixel))
            for pixel, original in zip(adversarial, image)
        ]
        adversarial = [max(0.0, min(1.0, pixel)) for pixel in adversarial]
    return adversarial
