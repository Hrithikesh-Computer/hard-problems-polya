import numpy as np
import pytest

from test_support import load_module

trackml = load_module("trackml_baseline", "kaggle/trackml-particle-tracking/baseline.py")


def test_candidate_edges_wrap_phi_across_pi_boundary() -> None:
    hits = np.array([[-1.0, 0.01, 2.0], [-1.0, -0.01, 2.5], [1.0, 0.0, 2.0]])
    edges = trackml.candidate_edges(hits, max_delta_phi=0.03, max_delta_r=1, max_delta_z=1)
    assert [(left, right) for left, right, _ in edges] == [(0, 1)]
    assert edges[0][2] >= 0


def test_cylindrical_features_reject_malformed_or_nonfinite_hits() -> None:
    with pytest.raises(ValueError):
        trackml.cylindrical_features(np.array([1.0, 2.0, 3.0]))
    with pytest.raises(ValueError):
        trackml.cylindrical_features(np.array([[1.0, np.nan, 2.0]]))


def test_candidate_edges_reject_invalid_limits() -> None:
    hits = np.array([[1.0, 0.0, 0.0]])
    with pytest.raises(ValueError):
        trackml.candidate_edges(hits, max_delta_phi=np.nan)


def test_connected_track_baseline_assigns_nearby_hits_and_empty_events() -> None:
    hits = np.array([[1.0, 0.0, 0.0], [2.0, 0.0, 0.0], [3.0, 0.0, 0.0], [0.0, 2.0, 0.0]])

    assert trackml.connected_track_baseline(hits).tolist() == [1, 1, 1, 2]
    assert trackml.connected_track_baseline(np.empty((0, 3))).tolist() == []
