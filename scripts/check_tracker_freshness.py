import argparse
import csv
from datetime import date, timedelta
from pathlib import Path
from typing import TypedDict


class ReviewItem(TypedDict):
    """Represent a tracker row and its scheduled review date."""

    review_date: date
    row: str


def check_tracker(path: str, today: date) -> list[str]:
    """Return attempted or completed tracker rows whose review date has passed."""
    text = Path(path).read_text(encoding="utf-8")
    stale: list[str] = []

    for line in text.splitlines():
        if not line.strip().startswith("|"):
            continue
        values = [cell.strip() for cell in next(csv.reader([line.strip().strip("|")], delimiter="|"))]
        if len(values) != 10 or values[0] == "#":
            continue
        review_value, status = values[8], values[9].casefold()
        if status not in {"attempted", "solved", "re-solved"} or not review_value:
            continue
        review_date = date.fromisoformat(review_value)
        if review_date < today:
            stale.append(line)

    return stale


def review_queue(path: str, today: date, within_days: int = 7) -> list[ReviewItem]:
    """Return attempted or completed tracker rows due in a bounded date window."""
    if isinstance(within_days, bool) or not isinstance(within_days, int) or within_days < 0:
        raise ValueError("within_days must be a non-negative integer")

    deadline = today + timedelta(days=within_days)
    queue: list[ReviewItem] = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip().startswith("|"):
            continue
        values = [cell.strip() for cell in next(csv.reader([line.strip().strip("|")], delimiter="|"))]
        if len(values) != 10 or values[0] == "#":
            continue
        review_value, status = values[8], values[9].casefold()
        if status not in {"attempted", "solved", "re-solved"} or not review_value:
            continue
        review_date = date.fromisoformat(review_value)
        if today <= review_date <= deadline:
            queue.append({"review_date": review_date, "row": line})
    return sorted(queue, key=lambda item: item["review_date"])


def main(argv: list[str] | None = None, today: date | None = None) -> int:
    """Report review freshness; fail only when strict enforcement is requested."""
    parser = argparse.ArgumentParser(
        description="Report overdue and upcoming problem reviews from tracker.md."
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="exit with status 1 when overdue reviews exist (default: report only)",
    )
    args = parser.parse_args(argv)

    current_date = today if today is not None else date.today()
    stale_rows = check_tracker("tracker.md", current_date)
    upcoming = review_queue("tracker.md", current_date)

    if stale_rows:
        print(f"Overdue problem reviews: {len(stale_rows)}")
        print("\n".join(stale_rows))
    else:
        print("No overdue problem reviews.")

    if upcoming:
        print("Reviews due within 7 days:")
        print("\n".join(str(item["row"]) for item in upcoming))

    if stale_rows and args.strict:
        print(
            "Strict freshness check failed. Re-solve the listed problems and update "
            "their review dates only after recording the review."
        )
        return 1

    if stale_rows:
        print(
            "Advisory mode: review backlog reported without failing the check. "
            "Use --strict to enforce the schedule."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
