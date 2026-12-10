import argparse
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START_MARKER = "<!-- tracker-dashboard:start -->"
END_MARKER = "<!-- tracker-dashboard:end -->"
COLUMNS = (
    "#",
    "Platform",
    "Problem",
    "Rating",
    "Tags",
    "Started",
    "Solved",
    "Hint level",
    "Next review",
    "Status",
)


def parse_tracker(tracker_text: str) -> list[dict[str, str]]:
    """Parse tracker Markdown rows into dictionaries."""
    rows: list[dict[str, str]] = []
    for line in tracker_text.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = next(csv.reader([line.strip().strip("|")], delimiter="|"))
        values = [cell.strip() for cell in cells]
        if tuple(values) == COLUMNS or all(not cell.strip(" :-") for cell in values):
            continue
        if len(values) != len(COLUMNS):
            raise ValueError(f"Tracker row has {len(values)} cells; expected {len(COLUMNS)}: {line}")
        rows.append(dict(zip(COLUMNS, values, strict=True)))
    return rows


def render_dashboard(tracker_text: str) -> str:
    """Render the README progress dashboard for tracker rows."""
    rows = parse_tracker(tracker_text)
    platforms: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        platforms[row["Platform"]].append(row)

    def attempted(row: dict[str, str]) -> bool:
        status = row["Status"].casefold()
        return bool(row["Solved"] and row["Solved"] not in {"—", "-"}) or status in {
            "attempted",
            "implemented",
            "solved",
        }

    def solved(row: dict[str, str]) -> bool:
        return bool(row["Solved"] and row["Solved"] not in {"—", "-"}) or row["Status"].casefold() in {
            "implemented",
            "solved",
        }

    attempted_total = sum(attempted(row) for row in rows)
    solved_total = sum(solved(row) for row in rows)
    output = [
        "<!-- Generated from tracker.md by scripts/generate_dashboard.py. -->",
        f"**Tracked:** {len(rows)} | **Attempted:** {attempted_total} | **Solved:** {solved_total}",
        "",
        "Attempted includes solved problems.",
        "",
        "| Platform | Tracked | Attempted | Solved | Completion |",
        "|---|---:|---:|---:|---:|",
    ]
    for platform, platform_rows in sorted(platforms.items(), key=lambda item: item[0].casefold()):
        platform_attempted = sum(attempted(row) for row in platform_rows)
        platform_solved = sum(solved(row) for row in platform_rows)
        completion = round(100 * platform_solved / len(platform_rows)) if platform_rows else 0
        output.append(
            f"| {platform} | {len(platform_rows)} | {platform_attempted} | {platform_solved} | {completion}% |"
        )
    return "\n".join(output)


def update_dashboard(readme_path: Path, tracker_path: Path, check: bool = False) -> bool:
    """Update or validate the README tracker dashboard section."""
    readme = readme_path.read_text(encoding="utf-8")
    if readme.count(START_MARKER) != 1 or readme.count(END_MARKER) != 1:
        raise ValueError("README must contain exactly one tracker dashboard marker pair")
    start = readme.index(START_MARKER) + len(START_MARKER)
    end = readme.index(END_MARKER)
    if end < start:
        raise ValueError("Tracker dashboard markers are out of order")

    dashboard = render_dashboard(tracker_path.read_text(encoding="utf-8"))
    expected = readme[:start] + "\n" + dashboard + "\n" + readme[end:]
    if check:
        return readme == expected
    readme_path.write_text(expected, encoding="utf-8")
    return True


def main(argv: list[str] | None = None) -> int:
    """Run the dashboard generator command."""
    parser = argparse.ArgumentParser(description="Generate the README progress dashboard from tracker.md.")
    parser.add_argument("--check", action="store_true", help="fail if the README dashboard is stale")
    parser.add_argument("--readme", type=Path, default=ROOT / "README.md")
    parser.add_argument("--tracker", type=Path, default=ROOT / "tracker.md")
    arguments = parser.parse_args(argv)

    try:
        current = update_dashboard(arguments.readme, arguments.tracker, check=arguments.check)
    except ValueError as error:
        parser.error(str(error))
    if arguments.check and not current:
        print("README dashboard is stale; run python scripts/generate_dashboard.py")
        return 1
    if not arguments.check:
        print(f"Updated {arguments.readme}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
