import random


def deterministic_frame_indices(frame_count: int, frames_per_video: int, seed: int = 0) -> list[int]:
    if frame_count <= 0:
        return []
    if frames_per_video <= 0:
        raise ValueError("frames_per_video must be positive")
    randomizer = random.Random(seed)
    if frame_count <= frames_per_video:
        return list(range(frame_count))
    return sorted(randomizer.sample(range(frame_count), frames_per_video))


def temporal_probability(frame_probabilities: list[float], method: str = "mean") -> float:
    if not frame_probabilities:
        return 0.5
    if method == "max":
        return max(frame_probabilities)
    if method == "median":
        ordered = sorted(frame_probabilities)
        middle = len(ordered) // 2
        return ordered[middle] if len(ordered) % 2 else (ordered[middle - 1] + ordered[middle]) / 2
    if method == "mean":
        return sum(frame_probabilities) / len(frame_probabilities)
    raise ValueError("unknown aggregation method")


def grouped_video_splits(video_groups, labels, folds: int = 5, seed: int = 0):
    """Make deterministic, subject/group-isolated folds for video-level labels."""
    import numpy as np
    from sklearn.model_selection import StratifiedGroupKFold

    video_groups = np.asarray(video_groups).reshape(-1)
    labels = np.asarray(labels).reshape(-1)
    if len(video_groups) != len(labels) or len(labels) == 0:
        raise ValueError("video_groups and labels must have equal, non-zero lengths")
    if folds < 2 or folds > len(np.unique(video_groups)):
        raise ValueError("folds must be between 2 and the number of unique groups")
    splitter = StratifiedGroupKFold(n_splits=folds, shuffle=True, random_state=seed)
    return [
        (train_indices.tolist(), validation_indices.tolist())
        for train_indices, validation_indices in splitter.split(np.zeros((len(labels), 1)), labels, groups=video_groups)
    ]
