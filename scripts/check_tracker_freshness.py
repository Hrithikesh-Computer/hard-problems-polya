import re
from datetime import date
from pathlib import Path


def check_tracker(path: str, today: date) -> list[str]:
    text = Path(path).read_text(encoding="utf-8")
    stale: list[str] = []

    for line in text.splitlines():
        if "| Implemented |" not in line:
            continue
        match = re.search(r"\| (\d{4}-\d{2}-\d{2}) \| Implemented \|", line)
        if match:
            review_date = date.fromisoformat(match.group(1))
            if review_date < today:
                stale.append(line)

    return stale


if __name__ == "__main__":
    stale_rows = check_tracker("tracker.md", date.today())
    if stale_rows:
        print("Stale implemented rows:")
        print("\n".join(stale_rows))
        raise SystemExit(1)
