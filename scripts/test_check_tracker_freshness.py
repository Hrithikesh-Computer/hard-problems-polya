from datetime import date

from scripts.check_tracker_freshness import check_tracker


def test_check_tracker_reports_past_implemented_reviews(tmp_path) -> None:
    tracker = tmp_path / "tracker.md"
    tracker.write_text(
        "| 1 | LeetCode | A | Hard | dp | 2026-01-01 | 2026-01-02 | 0 | 2026-01-09 | Implemented |\n"
        "| 2 | LeetCode | B | Hard | dp | 2026-01-01 |  | 0 |  | Planned |\n",
        encoding="utf-8",
    )

    stale = check_tracker(str(tracker), date(2026, 1, 10))

    assert len(stale) == 1
    assert "| 1 | LeetCode | A |" in stale[0]


def test_check_tracker_accepts_future_review_dates(tmp_path) -> None:
    tracker = tmp_path / "tracker.md"
    tracker.write_text(
        "| 1 | LeetCode | A | Hard | dp | 2026-01-01 | 2026-01-02 | 0 | 2026-01-11 | Implemented |\n",
        encoding="utf-8",
    )

    assert check_tracker(str(tracker), date(2026, 1, 10)) == []
