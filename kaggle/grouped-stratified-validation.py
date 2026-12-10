def grouped_stratified_splits(
    groups: list[int], labels: list[int], folds: int = 5, seed: int = 0
) -> list[tuple[list[int], list[int]]]:
    if len(groups) != len(labels):
        raise ValueError("groups and labels must have equal length")
    if not groups:
        raise ValueError("groups and labels must not be empty")
    if folds < 2:
        raise ValueError("folds must be at least 2")
    if any(label not in (0, 1) for label in labels):
        raise ValueError("labels must be binary")
    unique_groups = sorted(set(groups))
    if folds > len(unique_groups):
        raise ValueError("folds must not exceed the number of unique groups")
    import random

    randomizer = random.Random(seed)
    randomizer.shuffle(unique_groups)
    fold_groups: list[list[int]] = [[] for _ in range(folds)]
    fold_class_counts = [[0, 0] for _ in range(folds)]
    group_indices = {
        group: [i for i, current_group in enumerate(groups) if current_group == group] for group in unique_groups
    }
    group_class_counts = {
        group: [
            sum(labels[i] == 0 for i in indices),
            sum(labels[i] == 1 for i in indices),
        ]
        for group, indices in group_indices.items()
    }
    target_class_counts = [
        sum(label == 0 for label in labels) / folds,
        sum(label == 1 for label in labels) / folds,
    ]

    ordered = sorted(unique_groups, key=lambda group: len(group_indices[group]), reverse=True)
    for group in ordered:
        class_counts = group_class_counts[group]

        def imbalance(candidate_fold: int) -> float:
            return sum(
                (
                    fold_class_counts[fold][label]
                    + (class_counts[label] if fold == candidate_fold else 0)
                    - target_class_counts[label]
                )
                ** 2
                / max(target_class_counts[label], 1)
                for fold in range(folds)
                for label in range(2)
            )

        fold = min(range(folds), key=imbalance)
        fold_class_counts[fold] = [fold_class_counts[fold][label] + class_counts[label] for label in range(2)]
        fold_groups[fold].extend(group_indices[group])

    splits = []
    all_indices = set(range(len(groups)))
    for validation in fold_groups:
        validation_set = set(validation)
        splits.append((sorted(all_indices - validation_set), validation))
    return splits
