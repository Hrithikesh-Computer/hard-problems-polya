import math


def _validate_image_and_gradient(image: list[float], gradient: list[float]) -> None:
    if len(image) != len(gradient):
        raise ValueError("image and gradient must have equal length")
    if not image:
        raise ValueError("image must not be empty")
    if any(not math.isfinite(float(value)) for value in [*image, *gradient]):
        raise ValueError("image and gradient values must be finite")
    if any(value < 0.0 or value > 1.0 for value in image):
        raise ValueError("image values must be in [0, 1]")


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


def pgd(
    image: list[float],
    loss_gradient,
    epsilon: float,
    alpha: float,
    steps: int,
    loss=None,
) -> list[float]:
    """Return a projected PGD iterate.

    If loss is supplied, return the observed iterate with highest loss.
    Otherwise, return the final projected iterate.
    """
    if not callable(loss_gradient):
        raise TypeError("loss_gradient must be callable")
    if loss is not None and not callable(loss):
        raise TypeError("loss must be callable")
    if not image:
        raise ValueError("image must not be empty")
    if any(not math.isfinite(float(value)) for value in image):
        raise ValueError("image values must be finite")
    if any(value < 0.0 or value > 1.0 for value in image):
        raise ValueError("image values must be in [0, 1]")
    _validate_radius(epsilon)
    _validate_radius(alpha)
    if isinstance(steps, bool) or not isinstance(steps, int) or steps < 0:
        raise ValueError("steps must be a non-negative integer")

    adversarial = image[:]
    best = image[:]
    best_loss = loss(best) if loss is not None else None

    for _ in range(steps):
        gradient = loss_gradient(adversarial)
        _validate_image_and_gradient(adversarial, gradient)
        adversarial = fgsm(adversarial, gradient, alpha)
        adversarial = [
            max(original - epsilon, min(original + epsilon, pixel)) for pixel, original in zip(adversarial, image)
        ]
        adversarial = [max(0.0, min(1.0, pixel)) for pixel in adversarial]

        if loss is not None:
            candidate_loss = float(loss(adversarial))
            if not math.isfinite(candidate_loss):
                raise ValueError("loss values must be finite")
            if candidate_loss > best_loss:
                best = adversarial[:]
                best_loss = candidate_loss

    return best if loss is not None else adversarial


def logistic_regression_worst_case(
    image: list[float], gradient: list[float], epsilon: float
) -> tuple[float, list[float]]:
    """Return the worst-case perturbation and the corresponding adversarial image.

    This function assumes a logistic regression model and computes the worst-case
    perturbation in terms of the L-infinity norm, given the image, its gradient,
    and the perturbation radius epsilon.

    Args:
        image (list[float]): The original image as a list of pixel values.
        gradient (list[float]): The gradient of the loss with respect to the image.
        epsilon (float): The perturbation radius.

    Returns:
        tuple[float, list[float]]: A tuple containing the worst-case perturbation
        (L-infinity norm) and the corresponding adversarial image.
    """
    _validate_image_and_gradient(image, gradient)
    _validate_radius(epsilon)

    # Compute the worst-case perturbation in the direction of the gradient
    perturbation = [epsilon if g > 0 else -epsilon for g in gradient]
    adversarial = [max(0.0, min(1.0, i + p)) for i, p in zip(image, perturbation)]

    # Compute the L-infinity norm of the perturbation
    norm = max(abs(p) for p in perturbation)
    return norm, adversarial


def logistic_worst_case_logit_change(weights: list[float], epsilon: float) -> float:
    """Exact worst-case change in w^T x under an unrestricted L-infinity box."""
    if not weights:
        raise ValueError("weights must not be empty")
    if any(not math.isfinite(float(weight)) for weight in weights):
        raise ValueError("weights must be finite")
    _validate_radius(epsilon)
    return epsilon * sum(abs(weight) for weight in weights)


def attack_success_rate(labels: list[int], clean_predictions: list[int], attacked_predictions: list[int]) -> float:
    """Measure flips among samples that were correctly classified first."""
    if len(labels) != len(clean_predictions) or len(labels) != len(attacked_predictions):
        raise ValueError("labels and predictions must have equal length")

    correctly_classified = sum(label == clean for label, clean in zip(labels, clean_predictions))
    if correctly_classified == 0:
        return 0.0

    became_wrong = sum(
        label == clean and clean != attacked
        for label, clean, attacked in zip(labels, clean_predictions, attacked_predictions)
    )
    return became_wrong / correctly_classified
