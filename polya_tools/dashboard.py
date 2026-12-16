import argparse
import csv
from collections import defaultdict
from pathlib import Path

START_MARKER = "<!-- tracker-dashboard:start -->"
END_MARKER = "<!-- tracker-dashboard:end -->"
COLUMNS = (
    "#",
    "Platform",
    "Problem",
    "Rating",
    "Tags",
    "Started",
    "Last worked",
    "Hint level",
    "Next review",
    "Status",
)
CORE_PLATFORMS = {"atcoder", "codeforces", "cses", "kattis", "leetcode", "project euler"}
STATUS_VALUES = {"attempted", "solved", "re-solved"}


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
        row = dict(zip(COLUMNS, values, strict=True))
        if row["Status"].casefold() not in STATUS_VALUES:
            raise ValueError(f"Unknown tracker status {row['Status']!r}: {line}")
        rows.append(row)
    return rows


def render_dashboard(tracker_text: str) -> str:
    """Render separate core algorithm and side-project progress tables."""
    rows = parse_tracker(tracker_text)
    core_platforms: dict[str, list[dict[str, str]]] = defaultdict(list)
    side_platforms: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        destination = core_platforms if row["Platform"].casefold() in CORE_PLATFORMS else side_platforms
        destination[row["Platform"]].append(row)

    def attempted(row: dict[str, str]) -> bool:
        return row["Status"].casefold() in {"attempted", "solved", "re-solved"}

    def solved(row: dict[str, str]) -> bool:
        return row["Status"].casefold() in {"solved", "re-solved"}

    def re_solved(row: dict[str, str]) -> bool:
        return row["Status"].casefold() == "re-solved"

    def render_table(platforms: dict[str, list[dict[str, str]]]) -> list[str]:
        output = ["| Platform | Tracked | Attempted | Solved | Re-solved |", "|---|---:|---:|---:|---:|"]
        for platform, platform_rows in sorted(platforms.items(), key=lambda item: item[0].casefold()):
            output.append(
                f"| {platform} | {len(platform_rows)} | "
                f"{sum(attempted(row) for row in platform_rows)} | "
                f"{sum(solved(row) for row in platform_rows)} | "
                f"{sum(re_solved(row) for row in platform_rows)} |"
            )
        return output

    core_rows = [row for platform_rows in core_platforms.values() for row in platform_rows]
    output = [
        "<!-- Generated from tracker.md by scripts/generate_dashboard.py. -->",
        f"**Algorithmic problems — tracked:** {len(core_rows)} | "
        f"**Attempted:** {sum(attempted(row) for row in core_rows)} | "
        f"**Solved:** {sum(solved(row) for row in core_rows)} | "
        f"**Re-solved:** {sum(re_solved(row) for row in core_rows)}",
        "",
        "Only LeetCode, Codeforces, AtCoder, CSES, Kattis, and Project Euler are included above.",
        "",
        *render_table(core_platforms),
        "",
        "### Side projects",
        "",
        "These tracks are tracked separately and excluded from algorithmic-problem totals.",
        "",
        *render_table(side_platforms),
    ]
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


def main(argv: list[str] | None = None, *, root: Path | None = None) -> int:
    """Run the dashboard generator command."""
    repository_root = root or Path.cwd()
    parser = argparse.ArgumentParser(description="Generate the README progress dashboard from tracker.md.")
    parser.add_argument("--check", action="store_true", help="fail if the README dashboard is stale")
    parser.add_argument("--readme", type=Path, default=repository_root / "README.md")
    parser.add_argument("--tracker", type=Path, default=repository_root / "tracker.md")
    arguments = parser.parse_args(argv)

    try:
        current = update_dashboard(arguments.readme, arguments.tracker, check=arguments.check)
    except ValueError as error:
        parser.error(str(error))
    if arguments.check and not current:
        print("README dashboard is stale; run polya-dashboard")
        return 1
    if not arguments.check:
        print(f"Updated {arguments.readme}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
