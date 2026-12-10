import numpy as np


def cylindrical_features(hits: np.ndarray) -> np.ndarray:
    hits = np.asarray(hits, dtype=float)
    if hits.ndim != 2 or hits.shape[1] < 3:
        raise ValueError("hits must be a two-dimensional array with x, y, and z columns")
    if not np.isfinite(hits[:, :3]).all():
        raise ValueError("hit coordinates must be finite")
    x, y, z = hits[:, 0], hits[:, 1], hits[:, 2]
    return np.column_stack((np.sqrt(x * x + y * y), np.arctan2(y, x), z))


def candidate_edges(
    hits: np.ndarray,
    max_delta_phi: float = 0.2,
    max_delta_r: float = 20.0,
    max_delta_z: float = 50.0,
) -> list[tuple[int, int, float]]:
    """Build a small-event, geometric candidate graph (not a fitted track assignment)."""
    limits = (max_delta_phi, max_delta_r, max_delta_z)
    if any(not np.isfinite(limit) for limit in limits) or min(limits) < 0:
        raise ValueError("candidate limits must be non-negative")
    features = cylindrical_features(hits)
    edges = []
    for left in range(len(features)):
        for right in range(left + 1, len(features)):
            delta_phi = abs((features[right, 1] - features[left, 1] + np.pi) % (2 * np.pi) - np.pi)
            delta_r = abs(features[right, 0] - features[left, 0])
            delta_z = abs(features[right, 2] - features[left, 2])
            if delta_phi <= max_delta_phi and delta_r <= max_delta_r and delta_z <= max_delta_z:
                score = delta_phi + 0.01 * delta_r + 0.001 * delta_z
                edges.append((left, right, float(score)))
    return sorted(edges, key=lambda edge: edge[2])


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
            phi_delta = np.abs((features[candidates, 1] - features[i, 1] + np.pi) % (2 * np.pi) - np.pi)
            r_delta = np.abs(features[candidates, 0] - features[i, 0])
            z_delta = np.abs(features[candidates, 2] - features[i, 2])
            score = phi_delta + 0.01 * r_delta + 0.001 * z_delta
            for j in candidates[np.argsort(score)[:2]]:
                if not result[j]:
                    result[j] = next_track
        next_track += 1
    return result
