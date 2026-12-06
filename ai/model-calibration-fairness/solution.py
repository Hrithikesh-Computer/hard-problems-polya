def calibration_error(labels: list[int], probabilities: list[float], bins: int = 10) -> float:
    groups = [[] for _ in range(bins)]
    for label, probability in zip(labels, probabilities):
        index = min(bins-1, int(max(0.0, min(1.0, probability))*bins))
        groups[index].append((label, probability))

    error = 0.0
    total = len(labels)
    for group in groups:
        if group:
            accuracy = sum(label for label, _ in group)/len(group)
            confidence = sum(probability for _, probability in group)/len(group)
            error += len(group)/total*abs(accuracy-confidence)
    return error


def true_positive_rate(labels: list[int], predictions: list[int]) -> float:
    positives = [label for label in labels if label == 1]
    if not positives:
        return 0.0
    return sum(prediction == 1 for label, prediction in zip(labels, predictions) if label == 1)/len(positives)
