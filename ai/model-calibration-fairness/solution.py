import math


def _validate_binary(values: list[int], name: str) -> None:
    if any(value not in (0, 1) for value in values):
        raise ValueError(f"{name} must be binary")


def calibration_error(labels: list[int], probabilities: list[float], bins: int = 10) -> float:
    if bins <= 0:
        raise ValueError("bins must be positive")
    if len(labels) != len(probabilities):
        raise ValueError("labels and probabilities must have equal length")
    if not labels:
        raise ValueError("labels and probabilities must not be empty")
    if any(label not in (0, 1) for label in labels):
        raise ValueError("labels must be binary")
    if any(not math.isfinite(probability) or probability < 0.0 or probability > 1.0 for probability in probabilities):
        raise ValueError("probabilities must be finite values in [0, 1]")
    groups: list[list[tuple[int, float]]] = [[] for _ in range(bins)]
    for label, probability in zip(labels, probabilities):
        index = min(bins - 1, int(max(0.0, min(1.0, probability)) * bins))
        groups[index].append((label, probability))

    error = 0.0
    total = len(labels)
    for group in groups:
        if group:
            accuracy = sum(label for label, _ in group) / len(group)
            confidence = sum(probability for _, probability in group) / len(group)
            error += len(group) / total * abs(accuracy - confidence)
    return error


def true_positive_rate(labels: list[int], predictions: list[int]) -> float:
    if len(labels) != len(predictions):
        raise ValueError("labels and predictions must have equal length")
    _validate_binary(labels, "labels")
    _validate_binary(predictions, "predictions")
    positives = sum(label == 1 for label in labels)
    if positives == 0:
        return 0.0
    return sum(label == 1 and prediction == 1 for label, prediction in zip(labels, predictions)) / positives


def demographic_parity(labels: list[int], predictions: list[int], groups: list[int]) -> dict[int, float]:
    if len(labels) != len(predictions) or len(labels) != len(groups):
        raise ValueError("labels, predictions, and groups must have equal length")
    _validate_binary(labels, "labels")
    _validate_binary(predictions, "predictions")
    unique = sorted(set(groups))
    return {
        group: sum(predictions[i] == 1 for i in range(len(groups)) if groups[i] == group)
        / sum(g == group for g in groups)
        for group in unique
    }


def equalized_opportunity(labels: list[int], predictions: list[int], groups: list[int]) -> dict[int, float]:
    if len(labels) != len(predictions) or len(labels) != len(groups):
        raise ValueError("labels, predictions, and groups must have equal length")
    _validate_binary(labels, "labels")
    _validate_binary(predictions, "predictions")
    unique = sorted(set(groups))
    result = {}
    for group in unique:
        positive_predictions = sum(
            labels[i] == 1 and predictions[i] == 1 for i in range(len(groups)) if groups[i] == group
        )
        positives = sum(labels[i] == 1 for i in range(len(groups)) if groups[i] == group)
        result[group] = positive_predictions / positives if positives else 0.0
    return result
