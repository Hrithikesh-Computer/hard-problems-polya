import argparse
import csv
from pathlib import Path


def prepare_submission(
    ids: list,
    predictions: list,
    id_column: str,
    prediction_column: str,
    path: str | Path,
) -> None:
    """Write aligned identifier and prediction columns to CSV."""
    if len(ids) != len(predictions):
        raise ValueError("ids and predictions must have equal length")
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=[id_column, prediction_column])
        writer.writeheader()
        for identifier, prediction in zip(ids, predictions):
            writer.writerow({id_column: identifier, prediction_column: prediction})


def validate_rows(path: str | Path, expected_columns: list[str]) -> bool:
    """Validate submission column names and reject empty values."""
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != expected_columns:
            raise ValueError(f"expected columns {expected_columns}, got {reader.fieldnames}")
        for row in reader:
            if None in row:
                raise ValueError("submission contains more values than columns")
            if any(value is None or value == "" for value in row.values()):
                raise ValueError("submission contains an empty value")
    return True


def prepare_main(argv: list[str] | None = None) -> int:
    """Create an empty submission template."""
    parser = argparse.ArgumentParser(description="Create an empty submission CSV template.")
    parser.add_argument("output", type=Path)
    parser.add_argument("--id-column", default="Id")
    parser.add_argument("--prediction-column", default="Prediction")
    arguments = parser.parse_args(argv)
    prepare_submission([], [], arguments.id_column, arguments.prediction_column, arguments.output)
    return 0


def validate_main(argv: list[str] | None = None) -> int:
    """Validate a submission CSV from command-line arguments."""
    parser = argparse.ArgumentParser(description="Validate submission CSV columns and values.")
    parser.add_argument("csv", type=Path)
    parser.add_argument("columns", help="comma-separated expected column names")
    arguments = parser.parse_args(argv)
    validate_rows(arguments.csv, arguments.columns.split(","))
    print("submission: valid")
    return 0
