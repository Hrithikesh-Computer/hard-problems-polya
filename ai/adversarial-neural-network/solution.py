import math
import random
from numbers import Real


def _finite_float(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be a real number")
    value = float(value)
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    return value


def _validate_image_and_gradient(image: list[float], gradient: list[float]) -> None:
    if len(image) != len(gradient):
        raise ValueError("image and gradient must have equal length")
    if not image:
        raise ValueError("image must not be empty")
    for index, value in enumerate(image):
        pixel = _finite_float(value, f"image[{index}]")
        if pixel < 0.0 or pixel > 1.0:
            raise ValueError("image values must be in [0, 1]")
    for index, value in enumerate(gradient):
        _finite_float(value, f"gradient[{index}]")


def _validate_radius(epsilon: float) -> None:
    epsilon = _finite_float(epsilon, "epsilon")
    if epsilon < 0:
        raise ValueError("epsilon must be finite and non-negative")


def fgsm(image: list[float], gradient: list[float], epsilon: float) -> list[float]:
    """Return a one-step L-infinity attack clipped to [0, 1]."""
    _validate_image_and_gradient(image, gradient)
    _validate_radius(epsilon)
    epsilon = float(epsilon)

    attacked = []
    for pixel, derivative in zip(image, gradient):
        pixel = float(pixel)
        derivative = float(derivative)
        if derivative > 0:
            candidate = pixel + epsilon
        elif derivative < 0:
            candidate = pixel - epsilon
        else:
            candidate = pixel
        attacked.append(max(0.0, min(1.0, candidate)))
    return attacked


def project_pgd_step(image: list[float], original: list[float], epsilon: float) -> list[float]:
    """Project onto [0,1]^n intersected with the original L-infinity box."""
    if len(image) != len(original):
        raise ValueError("image and original must have equal length")
    if not image:
        raise ValueError("image must not be empty")
    _validate_radius(epsilon)
    for index, value in enumerate([*image, *original]):
        _finite_float(value, f"image[{index}]")
    for index, value in enumerate(original):
        pixel = _finite_float(value, f"original[{index}]")
        if pixel < 0.0 or pixel > 1.0:
            raise ValueError("original image values must be in [0, 1]")
    epsilon = float(epsilon)

    return [
        max(0.0, min(1.0, max(pixel_original - epsilon, min(pixel_original + epsilon, pixel))))
        for pixel, pixel_original in zip(map(float, image), map(float, original))
    ]


def pgd(
    image: list[float],
    loss_gradient,
    epsilon: float,
    alpha: float | None = None,
    steps: int = 10,
    loss=None,
    random_start: bool = False,
    rng=None,
) -> list[float]:
    """Return a projected PGD iterate with optional best-loss tracking."""
    if not callable(loss_gradient):
        raise TypeError("loss_gradient must be callable")
    if loss is not None and not callable(loss):
        raise TypeError("loss must be callable")
    if not image:
        raise ValueError("image must not be empty")
    clean = [_finite_float(value, f"image[{index}]") for index, value in enumerate(image)]
    if any(value < 0.0 or value > 1.0 for value in clean):
        raise ValueError("image values must be in [0, 1]")
    _validate_radius(epsilon)
    epsilon = float(epsilon)
    if not isinstance(random_start, bool):
        raise TypeError("random_start must be a boolean")
    if rng is not None and not callable(getattr(rng, "uniform", None)):
        raise TypeError("rng must provide a uniform method")
    if isinstance(steps, bool) or not isinstance(steps, int) or steps < 0:
        raise ValueError("steps must be a non-negative integer")
    if alpha is None:
        if steps == 0:
            raise ValueError("steps must be positive when alpha is omitted")
        alpha = 2.5 * epsilon / steps
    _validate_radius(alpha)
    alpha = float(alpha)

    adversarial = clean[:]
    if random_start:
        generator = rng if rng is not None else random
        adversarial = [
            max(original - epsilon, min(original + epsilon, generator.uniform(original - epsilon, original + epsilon)))
            for original in clean
        ]
        adversarial = [max(0.0, min(1.0, pixel)) for pixel in adversarial]

    best = adversarial[:]
    best_loss = _finite_loss(loss(best), "loss") if loss is not None else None

    for _ in range(steps):
        gradient = loss_gradient(adversarial)
        _validate_image_and_gradient(adversarial, gradient)
        adversarial = fgsm(adversarial, gradient, alpha)
        adversarial = project_pgd_step(adversarial, image, epsilon)

        if loss is not None:
            candidate_loss = _finite_loss(loss(adversarial), "loss")
            if candidate_loss > best_loss:
                best = adversarial[:]
                best_loss = candidate_loss

    return best if loss is not None else adversarial


def _finite_loss(value: object, name: str) -> float:
    value = _finite_float(value, name)
    return value


def pgd_random_restarts(
    image: list[float],
    loss_gradient,
    epsilon: float,
    alpha: float | None = None,
    steps: int = 10,
    loss=None,
    restarts: int = 1,
    rng=None,
) -> list[float]:
    """Run PGD from several random feasible starts and return the best result."""
    if isinstance(restarts, bool) or not isinstance(restarts, int) or restarts <= 0:
        raise ValueError("restarts must be a positive integer")
    if rng is not None and not callable(getattr(rng, "uniform", None)):
        raise TypeError("rng must provide a uniform method")

    best = None
    best_loss = None
    last = None
    generator = rng if rng is not None else random
    for restart in range(restarts):
        candidate = pgd(
            image,
            loss_gradient,
            epsilon,
            alpha,
            steps,
            loss,
            random_start=(restart > 0),
            rng=generator,
        )
        last = candidate
        if loss is not None:
            candidate_loss = _finite_loss(loss(candidate), "loss")
            if best_loss is None or candidate_loss > best_loss:
                best = candidate
                best_loss = candidate_loss
    return best if best is not None else last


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
    epsilon = float(epsilon)
    perturbation = [epsilon if g > 0 else (-epsilon if g < 0 else 0.0) for g in map(float, gradient)]
    adversarial = [max(0.0, min(1.0, i + p)) for i, p in zip(image, perturbation)]

    norm = max(
        (abs(pixel_original - pixel_attacked) for pixel_original, pixel_attacked in zip(image, adversarial)),
        default=0.0,
    )
    return norm, adversarial


def logistic_worst_case_logit_change(weights: list[float], epsilon: float) -> float:
    """Exact worst-case change in w^T x under an unrestricted L-infinity box."""
    if not weights:
        raise ValueError("weights must not be empty")
    weights = [_finite_float(weight, f"weights[{index}]") for index, weight in enumerate(weights)]
    _validate_radius(epsilon)
    return epsilon * sum(abs(weight) for weight in weights)


def attack_success_rate(labels: list[int], clean_predictions: list[int], attacked_predictions: list[int]) -> float:
    """Measure flips among samples that were correctly classified first."""
    if len(labels) != len(clean_predictions) or len(labels) != len(attacked_predictions):
        raise ValueError("labels and predictions must have equal length")
    predictions = [*clean_predictions, *attacked_predictions]
    for index, label in enumerate(labels):
        if isinstance(label, bool) or not isinstance(label, int) or label not in (0, 1):
            raise ValueError(f"labels[{index}] must be 0 or 1")
    for index, prediction in enumerate(predictions):
        if isinstance(prediction, bool) or not isinstance(prediction, int) or prediction not in (0, 1):
            raise ValueError(f"predictions[{index}] must be 0 or 1")

    correctly_classified = sum(label == clean for label, clean in zip(labels, clean_predictions))
    if correctly_classified == 0:
        return 0.0

    became_wrong = sum(
        label == clean and clean != attacked
        for label, clean, attacked in zip(labels, clean_predictions, attacked_predictions)
    )
    return became_wrong / correctly_classified


def expected_calibration_error(labels: list[int], probabilities: list[float], bins: int = 10) -> float:
    """Compute equal-width binned expected calibration error (ECE)."""
    if len(labels) != len(probabilities):
        raise ValueError("labels and probabilities must have equal length")
    for index, label in enumerate(labels):
        if isinstance(label, bool) or not isinstance(label, int) or label not in (0, 1):
            raise ValueError(f"labels[{index}] must be 0 or 1")
    if isinstance(bins, bool) or not isinstance(bins, int) or bins <= 0:
        raise ValueError("bins must be a positive integer")

    groups: list[list[tuple[int, float]]] = [[] for _ in range(bins)]
    for label, probability in zip(labels, probabilities):
        if isinstance(probability, bool):
            raise ValueError("probabilities must be finite and in [0, 1]")
        if not isinstance(probability, Real):
            raise TypeError("probabilities must be real numbers")
        if not math.isfinite(probability) or probability < 0.0 or probability > 1.0:
            raise ValueError("probabilities must be finite and in [0, 1]")
        index = min(bins - 1, int(probability * bins))
        groups[index].append((label, probability))

    if not labels:
        return 0.0

    ece = 0.0
    for group in groups:
        if group:
            accuracy = sum(label for label, _ in group) / len(group)
            confidence = sum(probability for _, probability in group) / len(group)
            ece += len(group) / len(labels) * abs(accuracy - confidence)
    return ece
