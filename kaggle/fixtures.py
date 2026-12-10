import csv
import random
from pathlib import Path

FALLBACK_FIXTURE_DIR = Path(__file__).resolve().parent / "fixtures"


def write_synthetic_fixtures(directory: Path | None = None) -> dict[str, Path]:
    """Create dependency-free tiny CSV fixtures for Kaggle helper smoke tests."""
    directory = directory or FALLBACK_FIXTURE_DIR
    directory.mkdir(parents=True, exist_ok=True)

    classification = directory / "classification.csv"
    with classification.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["id", "text", "label", "group"])
        for index in range(40):
            label = index % 2
            writer.writerow([index, f"synthetic example {index}", label, index % 5])

    forecasting = directory / "forecasting.csv"
    rng = random.Random(20261210)
    with forecasting.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["item", "time", "target"])
        for item in range(3):
            value = 10.0
            for time in range(30):
                value = value * 0.98 + rng.uniform(-0.2, 0.2)
                writer.writerow([item, time, round(value, 6)])

    adversarial = directory / "adversarial_validation.csv"
    with adversarial.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["row", "feature", "label", "split"])
        rng = random.Random(20261211)
        for row in range(60):
            split = "train" if row < 40 else "test"
            writer.writerow([row, round(rng.random(), 6), row % 2, split])

    return {
        "classification": classification,
        "forecasting": forecasting,
        "adversarial": adversarial,
    }


def load_fixture(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))
