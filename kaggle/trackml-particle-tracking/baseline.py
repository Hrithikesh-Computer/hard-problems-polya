import numpy as np


def cylindrical_features(hits: np.ndarray) -> np.ndarray:
    x, y, z = hits[:, 0], hits[:, 1], hits[:, 2]
    return np.column_stack((np.sqrt(x * x + y * y), np.arctan2(y, x), z))


def connected_track_baseline(hits: np.ndarray) -> np.ndarray:
    features = cylindrical_features(hits)
    result = np.zeros(len(hits), dtype=np.int64)
    next_track = 1
    for i in range(len(hits)):
        if result[i]:
            continue
        result[i] = next_track
        candidates = np.arange(i + 1, min(i + 11, len(hits)))
        if len(candidates):
            phi_delta = np.abs(
                (features[candidates, 1] - features[i, 1] + np.pi) % (2 * np.pi) - np.pi
            )
            r_delta = np.abs(features[candidates, 0] - features[i, 0])
            z_delta = np.abs(features[candidates, 2] - features[i, 2])
            score = phi_delta + 0.01 * r_delta + 0.001 * z_delta
            for j in candidates[np.argsort(score)[:2]]:
                if not result[j]:
                    result[j] = next_track
        next_track += 1
    return result
