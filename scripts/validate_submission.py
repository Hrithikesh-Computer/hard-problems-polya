import csv
import sys


def validate_rows(path: str, expected_columns: list[str]) -> bool:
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


def main() -> None:
    """Validate a submission CSV from command-line arguments."""
    if len(sys.argv) != 3:
        raise SystemExit("usage: validate_submission.py <csv> <comma-separated-columns>")
    columns = sys.argv[2].split(",")
    validate_rows(sys.argv[1], columns)
    print("submission: valid")


if __name__ == "__main__":
    main()
