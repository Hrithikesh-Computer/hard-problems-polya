import json
import math
import sys
from pathlib import Path

REQUIRED_METADATA = ("seed", "command", "hardware", "python")


def check_benchmark(actual_path: str, baseline_path: str) -> bool:
    """Validate benchmark metrics and required reproducibility metadata."""
    actual_file = Path(actual_path)
    baseline_file = Path(baseline_path)

    missing_files = [str(path) for path in (actual_file, baseline_file) if not path.is_file()]
    if missing_files:
        raise FileNotFoundError("benchmark file not found: " + ", ".join(missing_files))

    actual = json.loads(actual_file.read_text(encoding="utf-8"))
    baseline = json.loads(baseline_file.read_text(encoding="utf-8"))
    if not isinstance(actual, dict) or not isinstance(baseline, dict):
        raise RuntimeError("benchmark files must contain JSON objects")

    missing = [key for key in REQUIRED_METADATA if key not in actual]
    if missing:
        raise RuntimeError("benchmark metadata missing required fields: " + ", ".join(missing))
    if "mean" not in actual:
        raise RuntimeError("benchmark metric missing required field: mean")
    missing_baseline = [key for key in ("mean", "maximum_mean_regression", "minimum_accuracy") if key not in baseline]
    if missing_baseline:
        raise RuntimeError("benchmark baseline missing required fields: " + ", ".join(missing_baseline))
    if "accuracy" not in actual:
        raise RuntimeError("benchmark metric missing required field: accuracy")

    if isinstance(actual["seed"], bool) or not isinstance(actual["seed"], int):
        raise RuntimeError("benchmark seed must be an integer")
    if not isinstance(actual["command"], str) or not actual["command"].strip():
        raise RuntimeError("benchmark command must be a non-empty string")
    if not isinstance(actual["hardware"], str) or not actual["hardware"].strip():
        raise RuntimeError("benchmark hardware must be a non-empty string")
    if not isinstance(actual["python"], str) or not actual["python"].strip():
        raise RuntimeError("benchmark python must be a non-empty string")

    try:
        actual_mean = float(actual["mean"])
        actual_accuracy = float(actual["accuracy"])
        baseline_mean = float(baseline["mean"])
        limit = float(baseline["maximum_mean_regression"])
        minimum_accuracy = float(baseline["minimum_accuracy"])
    except (TypeError, ValueError) as error:
        raise RuntimeError("benchmark metrics and limits must be numeric") from error
    if not math.isfinite(actual_mean) or not 0.0 <= actual_mean <= 1.0:
        raise RuntimeError("benchmark mean must be finite and in [0, 1]")
    if not math.isfinite(actual_accuracy) or not 0.0 <= actual_accuracy <= 1.0:
        raise RuntimeError("benchmark accuracy must be finite and in [0, 1]")
    if not math.isfinite(baseline_mean) or not 0.0 <= baseline_mean <= 1.0:
        raise RuntimeError("benchmark baseline mean must be finite and in [0, 1]")
    if not math.isfinite(limit) or not 0.0 <= limit <= 1.0:
        raise RuntimeError("benchmark regression limit must be finite and in [0, 1]")
    if not math.isfinite(minimum_accuracy) or not 0.0 <= minimum_accuracy <= 1.0:
        raise RuntimeError("benchmark minimum accuracy must be finite and in [0, 1]")
    regression = actual_mean - baseline_mean
    if regression > limit:
        raise RuntimeError(f"benchmark mean regression {regression:.6f} exceeds limit {limit:.6f}")
    if actual_accuracy < minimum_accuracy:
        raise RuntimeError(f"benchmark accuracy {actual_accuracy:.6f} is below minimum {minimum_accuracy:.6f}")
    return True


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: check_benchmarks.py <actual.json> <baseline.json>")
    check_benchmark(sys.argv[1], sys.argv[2])
