from pathlib import Path

import pytest

from scripts.generate_dashboard import parse_tracker, render_dashboard, update_dashboard

TRACKER = """| # | Platform | Problem | Rating | Tags | Started | Solved | Hint level | Next review | Status |
|---|----------|---------|--------|------|---------|--------|-----------|-------------|--------|
| 1 | LeetCode | A | Hard | dp | 2026-01-01 | 2026-01-02 | 0 | 2026-01-09 | Verified |
| 2 | LeetCode | B | Hard | graph | 2026-01-01 |  | 2 |  | Planned |
| 3 | CSES | C | Advanced | scc | 2026-01-01 |  | 1 |  | Attempted |
"""


def test_parse_tracker_extracts_table_rows() -> None:
    rows = parse_tracker(TRACKER)

    assert len(rows) == 3
    assert rows[0]["Problem"] == "A"
    assert rows[1]["Status"] == "Planned"


def test_render_dashboard_counts_platform_progress() -> None:
    dashboard = render_dashboard(TRACKER)

    assert "**Tracked:** 3 | **Attempted:** 2 | **Verified solved:** 1" in dashboard
    assert "| CSES | 1 | 1 | 0 | 0% |" in dashboard
    assert "| LeetCode | 2 | 1 | 1 | 50% |" in dashboard


def test_update_dashboard_and_check_mode(tmp_path: Path) -> None:
    readme_path = tmp_path / "README.md"
    tracker_path = tmp_path / "tracker.md"
    readme_path.write_text(f"Before\n{START}\n{END}\nAfter\n", encoding="utf-8")
    tracker_path.write_text(TRACKER, encoding="utf-8")

    assert update_dashboard(readme_path, tracker_path)
    assert update_dashboard(readme_path, tracker_path, check=True)
    assert "| LeetCode | 2 | 1 | 1 | 50% |" in readme_path.read_text(encoding="utf-8")


def test_parse_tracker_rejects_malformed_rows() -> None:
    with pytest.raises(ValueError, match="expected 10"):
        parse_tracker("| only | three | cells |\n")


START = "<!-- tracker-dashboard:start -->"
END = "<!-- tracker-dashboard:end -->"
