def grouped_stratified_splits(
    groups: list[int], labels: list[int], folds: int = 5, seed: int = 0
) -> list[tuple[list[int], list[int]]]:
    if len(groups) != len(labels):
        raise ValueError("groups and labels must have equal length")
    if folds < 2:
        raise ValueError("folds must be at least 2")
    import random

    randomizer = random.Random(seed)
    unique_groups = sorted(set(groups))
    randomizer.shuffle(unique_groups)
    fold_groups = [[] for _ in range(folds)]
    positive_count = {fold: 0 for fold in range(folds)}
    total_count = {fold: 0 for fold in range(folds)}

    ordered = sorted(
        unique_groups, key=lambda group: sum(label for g, label in zip(groups, labels) if g == group), reverse=True
    )
    for group in ordered:
        indices = [i for i, g in enumerate(groups) if g == group]
        fold = min(range(folds), key=lambda f: positive_count[f] / max(total_count[f], 1))
        positive_count[fold] += sum(labels[i] for i in indices)
        total_count[fold] += len(indices)
        fold_groups[fold].extend(indices)

    splits = []
    all_indices = set(range(len(groups)))
    for validation in fold_groups:
        validation_set = set(validation)
        splits.append((sorted(all_indices - validation_set), validation))
    return splits
