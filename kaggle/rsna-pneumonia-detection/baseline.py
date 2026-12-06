def mean_dice(predicted_masks, true_masks) -> float:
    if not predicted_masks:
        return 0.0
    scores = []
    for predicted, true in zip(predicted_masks, true_masks):
        predicted_set = set(predicted)
        true_set = set(true)
        union = predicted_set | true_set
        scores.append(0.0 if not union else 2 * len(predicted_set & true_set) / len(union))
    return sum(scores) / len(scores)
