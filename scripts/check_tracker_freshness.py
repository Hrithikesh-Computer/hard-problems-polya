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


if __name__ == "__main__":
    today = date.today()
    stale_rows = check_tracker("tracker.md", today)
    upcoming = review_queue("tracker.md", today)
    if stale_rows:
        print("Overdue problem reviews:")
        print("\n".join(stale_rows))
    if upcoming:
        print("Reviews due within 7 days:")
        print("\n".join(str(item["row"]) for item in upcoming))
    if stale_rows:
        raise SystemExit(1)
