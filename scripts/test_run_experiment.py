import json

import pytest

from scripts.run_experiment import run_experiment


def test_run_experiment_trains_and_reports_measured_metric() -> None:
    try:
        result = run_experiment(seed=0, epochs=1000)
    except RuntimeError as exc:
        if "PyTorch is unavailable" in str(exc):
            pytest.skip(str(exc))
        raise

    assert result["status"] == "completed"
    assert isinstance(result["sample_count"], int)
    assert isinstance(result["accuracy"], float)
    assert isinstance(result["mean"], float)
    assert isinstance(result["final_training_loss"], float)
    assert isinstance(result["elapsed_seconds"], float)
    assert result["sample_count"] == 4
    assert result["accuracy"] == 1.0
    assert result["mean"] == 0.0
    assert result["final_training_loss"] >= 0.0
    assert result["elapsed_seconds"] >= 0.0
    json.dumps(result, allow_nan=False)


def test_run_experiment_rejects_invalid_configuration() -> None:
    with pytest.raises(TypeError):
        run_experiment(seed=True)
    with pytest.raises(ValueError):
        run_experiment(seed=0, epochs=0)
