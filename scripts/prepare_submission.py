import csv
import sys


def prepare_submission(ids: list, predictions: list, id_column: str, prediction_column: str, path: str) -> None:
    """Write aligned Kaggle-style identifier and prediction columns to CSV."""
    if len(ids) != len(predictions):
        raise ValueError("ids and predictions must have equal length")
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=[id_column, prediction_column])
        writer.writeheader()
        for identifier, prediction in zip(ids, predictions):
            writer.writerow({id_column: identifier, prediction_column: prediction})


def main() -> None:
    """Prepare an empty submission template."""
    if len(sys.argv) != 2:
        raise SystemExit("usage: prepare_submission.py <output.csv>")
    prepare_submission([], [], "Id", "Prediction", sys.argv[1])


if __name__ == "__main__":
    main()
