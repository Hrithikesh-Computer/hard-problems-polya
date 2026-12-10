import json
import sys
from pathlib import Path


def check_coverage(coverage_json: str, minimum_percent: float) -> bool:
    """Require a coverage report to meet or exceed a minimum percentage."""
    actual_file = Path(coverage_json)
    if not actual_file.exists():
        raise RuntimeError(f"coverage report does not exist: {coverage_json}")
    report = json.loads(actual_file.read_text(encoding="utf-8"))
    percent = float(report["totals"]["percent_covered"])
    if percent + 1e-9 < minimum_percent:
        raise RuntimeError(f"coverage {percent:.2f}% is below minimum {minimum_percent:.2f}%")
    return True


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: check_coverage.py <coverage.json> <minimum_percent>")
    check_coverage(sys.argv[1], float(sys.argv[2]))
