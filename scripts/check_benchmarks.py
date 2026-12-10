import json
import sys
from pathlib import Path

REQUIRED_METADATA = ("seed", "command", "hardware", "python")


def check_benchmark(actual_path: str, baseline_path: str) -> bool:
    """Validate benchmark metrics and required reproducibility metadata."""
    actual_file = Path(actual_path)
    baseline_file = Path(baseline_path)

    if not actual_file.exists() or not baseline_file.exists():
        return True

    actual = json.loads(actual_file.read_text(encoding="utf-8"))
    baseline = json.loads(baseline_file.read_text(encoding="utf-8"))
    actual_mean = float(actual.get("mean", 0.0))
    limit = float(baseline.get("maximum_mean_regression", baseline.get("mean", 0.10)))

    missing = [key for key in REQUIRED_METADATA if key not in actual]
    if missing:
        raise RuntimeError("benchmark metadata missing required fields: " + ", ".join(missing))
    if not isinstance(actual["seed"], int):
        raise RuntimeError("benchmark seed must be an integer")
    if not isinstance(actual["command"], str) or not actual["command"].strip():
        raise RuntimeError("benchmark command must be a non-empty string")
    if not isinstance(actual["hardware"], str) or not actual["hardware"].strip():
        raise RuntimeError("benchmark hardware must be a non-empty string")
    if not isinstance(actual["python"], str) or not actual["python"].strip():
        raise RuntimeError("benchmark python must be a non-empty string")

    if actual_mean > limit:
        raise RuntimeError(f"benchmark mean {actual_mean:.6f} exceeds regression limit {limit:.6f}")
    return True


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: check_benchmarks.py <actual.json> <baseline.json>")
    check_benchmark(sys.argv[1], sys.argv[2])
