def mean_dice(predicted_masks, true_masks) -> float:
    if len(predicted_masks) == 0:
        return 0.0
    if len(predicted_masks) != len(true_masks):
        raise ValueError("predicted_masks and true_masks must have equal length")
    scores = []
    for predicted, true in zip(predicted_masks, true_masks):
        predicted_set = set(predicted)
        true_set = set(true)
        denominator = len(predicted_set) + len(true_set)
        scores.append(1.0 if denominator == 0 else 2 * len(predicted_set & true_set) / denominator)
    return sum(scores) / len(scores)


def patient_group_splits(patient_ids, labels, folds: int = 5, seed: int = 0):
    """Return patient-isolated folds; this is a validation helper, not the RSNA metric."""
    import numpy as np
    from sklearn.model_selection import StratifiedGroupKFold

    patient_ids = np.asarray(patient_ids).reshape(-1)
    labels = np.asarray(labels).reshape(-1)
    if len(patient_ids) != len(labels) or len(labels) == 0:
        raise ValueError("patient_ids and labels must have equal, non-zero lengths")
    if folds < 2 or folds > len(np.unique(patient_ids)):
        raise ValueError("folds must be between 2 and the number of unique patients")
    splitter = StratifiedGroupKFold(n_splits=folds, shuffle=True, random_state=seed)
    return [
        (train_indices.tolist(), validation_indices.tolist())
        for train_indices, validation_indices in splitter.split(np.zeros((len(labels), 1)), labels, groups=patient_ids)
    ]
