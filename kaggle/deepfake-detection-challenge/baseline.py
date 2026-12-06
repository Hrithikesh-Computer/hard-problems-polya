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
